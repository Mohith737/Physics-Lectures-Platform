from __future__ import annotations

import asyncio
import json
import random

from loguru import logger
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.passwords import hash_password
from app.db.models import Course, Enrollment, Resource, User, Video, VideoProgress
from app.db.session import get_engine, get_sessionmaker

COURSE = {
    "title": "MIT 8.04 — Quantum Physics I",
    "description": (
        "A comprehensive introduction to quantum mechanics covering wave functions, "
        "the Schrödinger equation, energy eigenstates, the harmonic oscillator, "
        "and Dirac notation. Based on MIT OpenCourseWare 8.04."
    ),
    "thumbnail_url": "https://img.youtube.com/vi/lZ3bPUKo5zc/maxresdefault.jpg",
}

VIDEOS = [
    {
        "youtube_id": "lZ3bPUKo5zc",
        "title": "Lecture 1: Introduction to Superposition",
        "description": "An introduction to quantum mechanics through superposition. Covers the breakdown of classical determinism and the probabilistic nature of quantum systems.",
        "duration": 4567,
        "order_index": 1,
        "transcript_file": "lecture_01.txt",
        "topics": [
            {
                "start": 0,
                "end": 600,
                "content": "Course overview and motivation. Why classical physics fails at atomic scales.",
            },
            {
                "start": 600,
                "end": 1800,
                "content": "The principle of superposition. Two-state systems. Double-slit experiment.",
            },
            {
                "start": 1800,
                "end": 3000,
                "content": "Quantum states and probability amplitudes. Measurement and wavefunction collapse.",
            },
            {
                "start": 3000,
                "end": 4567,
                "content": "Operators and observables. Expectation values. Spin-1/2 systems preview.",
            },
        ],
    },
    {
        "youtube_id": "U6fI3brP8V4",
        "title": "Lecture 2: Experimental Facts of Life",
        "description": "Key experiments that forced quantum mechanics: photoelectric effect, Compton scattering, electron diffraction.",
        "duration": 4812,
        "order_index": 2,
        "transcript_file": "lecture_02.txt",
        "topics": [
            {
                "start": 0,
                "end": 900,
                "content": "The experimental crisis of classical physics. Blackbody radiation.",
            },
            {
                "start": 900,
                "end": 2000,
                "content": "Photoelectric effect. Einstein's photon hypothesis E=hf.",
            },
            {
                "start": 2000,
                "end": 3200,
                "content": "Compton scattering. Momentum of a photon p=h/lambda. Wave-particle duality.",
            },
            {
                "start": 3200,
                "end": 4812,
                "content": "de Broglie hypothesis. Electron diffraction. Heisenberg uncertainty principle.",
            },
        ],
    },
    {
        "youtube_id": "Ei8CFin00PY",
        "title": "Lecture 3: The Wave Function",
        "description": "The wavefunction as the fundamental object in quantum mechanics, probability interpretation, normalization, and expectation values.",
        "duration": 4675,
        "order_index": 3,
        "transcript_file": "lecture_03.txt",
        "topics": [
            {
                "start": 0,
                "end": 900,
                "content": "The wavefunction psi(x,t) as the quantum state. Probability interpretation.",
            },
            {
                "start": 900,
                "end": 2000,
                "content": "Normalization. Expectation values of position and momentum.",
            },
            {
                "start": 2000,
                "end": 3200,
                "content": "The Schrödinger equation. Hamiltonian H = p²/2m + V(x).",
            },
            {
                "start": 3200,
                "end": 4675,
                "content": "Separation of variables. Stationary states. Time evolution factor e^(-iEt/ℏ).",
            },
        ],
    },
    {
        "youtube_id": "NN2txluv1PY",
        "title": "Lecture 4: Expectations, Momentum, and Uncertainty",
        "description": "Expectation values, the momentum operator, and the mathematical structure of the uncertainty principle.",
        "duration": 4807,
        "order_index": 4,
        "transcript_file": "lecture_04.txt",
        "topics": [
            {
                "start": 0,
                "end": 1000,
                "content": "Ehrenfest's theorem: quantum expectation values obey classical equations.",
            },
            {
                "start": 1000,
                "end": 2200,
                "content": "Momentum operator p = -iℏd/dx. Calculating <p> and <p²>.",
            },
            {
                "start": 2200,
                "end": 3400,
                "content": "Uncertainty principle: σ_x·σ_p ≥ ℏ/2. Inherent quantum fuzziness.",
            },
            {
                "start": 3400,
                "end": 4807,
                "content": "Gaussian wave packets minimize uncertainty. Fourier transforms.",
            },
        ],
    },
    {
        "youtube_id": "lMFgfqRZYoc",
        "title": "Lecture 5: Operators and the Schrödinger Equation",
        "description": "Hermitian operators, eigenvalues and eigenstates, and the time-independent Schrödinger equation.",
        "duration": 4994,
        "order_index": 5,
        "transcript_file": "lecture_05.txt",
        "topics": [
            {
                "start": 0,
                "end": 1100,
                "content": "Linear operators. Position and momentum operators.",
            },
            {
                "start": 1100,
                "end": 2300,
                "content": "Hermitian operators have real eigenvalues. Orthogonality of eigenstates.",
            },
            {
                "start": 2300,
                "end": 3500,
                "content": "Commutator [x,p] = iℏ. Non-commuting observables and uncertainty.",
            },
            {
                "start": 3500,
                "end": 4994,
                "content": "Time-independent Schrödinger equation Hψ = Eψ. Energy eigenstates.",
            },
        ],
    },
    {
        "youtube_id": "TWpyhsPAK14",
        "title": "Lecture 6: Time Evolution and the Schrödinger Equation",
        "description": "Solving the Schrödinger equation, infinite square well, and energy quantization.",
        "duration": 4939,
        "order_index": 6,
        "transcript_file": "lecture_06.txt",
        "topics": [
            {
                "start": 0,
                "end": 1000,
                "content": "Setting up boundary conditions for bound states.",
            },
            {
                "start": 1000,
                "end": 2200,
                "content": "Infinite square well. Quantized energies E_n = n²π²ℏ²/(2mL²).",
            },
            {
                "start": 2200,
                "end": 3400,
                "content": "Energy eigenfunctions ψ_n(x) = √(2/L)sin(nπx/L). Orthonormality.",
            },
            {
                "start": 3400,
                "end": 4939,
                "content": "General time evolution in the infinite square well. Finite square well intro.",
            },
        ],
    },
    {
        "youtube_id": "Uk5DUtHY7LM",
        "title": "Lecture 7: More on Energy Eigenstates",
        "description": "The finite square well, quantum tunneling, and the harmonic oscillator setup.",
        "duration": 4554,
        "order_index": 7,
        "transcript_file": "lecture_07.txt",
        "topics": [
            {
                "start": 0,
                "end": 1100,
                "content": "Finite square well: exponential decay in forbidden regions.",
            },
            {
                "start": 1100,
                "end": 2300,
                "content": "Quantum tunneling through a barrier. Applications: alpha decay, tunnel diodes.",
            },
            {
                "start": 2300,
                "end": 3500,
                "content": "Delta function potential. Single bound state.",
            },
            {
                "start": 3500,
                "end": 4554,
                "content": "Harmonic oscillator V(x) = ½mω²x². Zero-point energy E₀ = ½ℏω.",
            },
        ],
    },
    {
        "youtube_id": "qu-jyrwW6hw",
        "title": "Lecture 8: Quantum Harmonic Oscillator",
        "description": "Analytic solution of the quantum harmonic oscillator and its eigenstates.",
        "duration": 4860,
        "order_index": 8,
        "transcript_file": "lecture_08.txt",
        "topics": [
            {
                "start": 0,
                "end": 1100,
                "content": "Why the harmonic oscillator is important: approximates any potential near a minimum.",
            },
            {
                "start": 1100,
                "end": 2300,
                "content": "Power series solution. Hermite polynomials H_n(x).",
            },
            {
                "start": 2300,
                "end": 3500,
                "content": "Wavefunctions ψ_n(x). Nodes: ψ_n has n nodes. Normalization constants.",
            },
            {
                "start": 3500,
                "end": 4860,
                "content": "Expectation values. Virial theorem. Classical vs quantum oscillator.",
            },
        ],
    },
    {
        "youtube_id": "jJX_1zT73U0",
        "title": "Lecture 9: Operator Methods for the Harmonic Oscillator",
        "description": "Elegant algebraic approach using raising and lowering (ladder) operators.",
        "duration": 4674,
        "order_index": 9,
        "transcript_file": "lecture_09.txt",
        "topics": [
            {
                "start": 0,
                "end": 1100,
                "content": "Factoring the Hamiltonian. Dimensionless position and momentum.",
            },
            {
                "start": 1100,
                "end": 2300,
                "content": "Ladder operators a⁺ and a⁻. Commutation relation [a⁻,a⁺]=1.",
            },
            {
                "start": 2300,
                "end": 3500,
                "content": "a⁺ raises energy by ℏω; a⁻ lowers. Ground state a⁻|0⟩=0.",
            },
            {
                "start": 3500,
                "end": 4674,
                "content": "Coherent states: eigenstates of a⁻. Most classical quantum states.",
            },
        ],
    },
    {
        "youtube_id": "VSqpYPgxcps",
        "title": "Lecture 10: Clicker Bonanza and Dirac Notation",
        "description": "Interactive clicker questions and introduction to abstract Dirac bra-ket notation.",
        "duration": 4892,
        "order_index": 10,
        "transcript_file": "lecture_10.txt",
        "topics": [
            {
                "start": 0,
                "end": 1100,
                "content": "Clicker review questions on harmonic oscillator and energy eigenstates.",
            },
            {
                "start": 1100,
                "end": 2300,
                "content": "Dirac notation: kets |ψ⟩, bras ⟨ψ|. Inner products. Hilbert space.",
            },
            {
                "start": 2300,
                "end": 3500,
                "content": "Operators as matrices. Hermitian conjugate. Completeness relation.",
            },
            {
                "start": 3500,
                "end": 4892,
                "content": "Change of basis. Position and momentum representations.",
            },
        ],
    },
    {
        "youtube_id": "iZKAtzK5WXM",
        "title": "Lecture 11: Dispersion of the Gaussian and the Finite Well",
        "description": "Time evolution of Gaussian wave packets, dispersion, and the finite square well bound states.",
        "duration": 4865,
        "order_index": 11,
        "transcript_file": "lecture_11.txt",
        "topics": [
            {
                "start": 0,
                "end": 1100,
                "content": "Time evolution of a Gaussian wave packet. Spreading and dispersion.",
            },
            {
                "start": 1100,
                "end": 2300,
                "content": "Group velocity vs phase velocity. Dispersion relation.",
            },
            {
                "start": 2300,
                "end": 3500,
                "content": "Finite square well: matching boundary conditions. Transcendental equations.",
            },
            {
                "start": 3500,
                "end": 4865,
                "content": "Bound state energies in the finite well. Penetration into classically forbidden region.",
            },
        ],
    },
    {
        "youtube_id": "lHhw_SExF1M",
        "title": "Lecture 12: The Dirac Well and Scattering off the Finite Step",
        "description": "Delta function potential, bound states and scattering, and scattering off a finite potential step.",
        "duration": 5028,
        "order_index": 12,
        "transcript_file": "lecture_12.txt",
        "topics": [
            {
                "start": 0,
                "end": 1100,
                "content": "Delta function potential V = -αδ(x). Single bound state energy.",
            },
            {
                "start": 1100,
                "end": 2300,
                "content": "Scattering off the delta function. Transmission and reflection coefficients.",
            },
            {
                "start": 2300,
                "end": 3700,
                "content": "Finite potential step: E > V and E < V cases. Reflection and transmission.",
            },
            {
                "start": 3700,
                "end": 5028,
                "content": "Quantum tunneling through a barrier. Tunneling probability. Applications.",
            },
        ],
    },
]

USERS = [
    {"username": "alice_quantum", "email": "alice@bootcamp.dev", "full_name": "Alice Chen"},
    {"username": "bob_physics", "email": "bob@bootcamp.dev", "full_name": "Bob Martinez"},
    {"username": "carol_wave", "email": "carol@bootcamp.dev", "full_name": "Carol Singh"},
    {"username": "david_spin", "email": "david@bootcamp.dev", "full_name": "David Kim"},
    {"username": "eve_entangle", "email": "eve@bootcamp.dev", "full_name": "Eve Patel"},
    {"username": "frank_heisenberg", "email": "frank@bootcamp.dev", "full_name": "Frank Muller"},
    {"username": "grace_schrodinger", "email": "grace@bootcamp.dev", "full_name": "Grace Liu"},
    {"username": "henry_planck", "email": "henry@bootcamp.dev", "full_name": "Henry Okonkwo"},
    {"username": "iris_dirac", "email": "iris@bootcamp.dev", "full_name": "Iris Johansson"},
    {"username": "jack_bohr", "email": "jack@bootcamp.dev", "full_name": "Jack Thompson"},
    {"username": "kate_feynman", "email": "kate@bootcamp.dev", "full_name": "Kate Ramirez"},
    {"username": "liam_pauli", "email": "liam@bootcamp.dev", "full_name": "Liam Nakamura"},
    {"username": "maya_debroglie", "email": "maya@bootcamp.dev", "full_name": "Maya Hassan"},
    {"username": "noah_born", "email": "noah@bootcamp.dev", "full_name": "Noah Petrov"},
    {"username": "olivia_wigner", "email": "olivia@bootcamp.dev", "full_name": "Olivia Brown"},
    {"username": "peter_hilbert", "email": "peter@bootcamp.dev", "full_name": "Peter Dubois"},
    {"username": "quinn_eigen", "email": "quinn@bootcamp.dev", "full_name": "Quinn Zhang"},
    {"username": "rachel_fourier", "email": "rachel@bootcamp.dev", "full_name": "Rachel Osei"},
    {"username": "sam_tunneling", "email": "sam@bootcamp.dev", "full_name": "Sam Andersson"},
    {"username": "tara_superpose", "email": "tara@bootcamp.dev", "full_name": "Tara Gupta"},
]

RESOURCES = [
    {
        "title": "MIT 8.04 Course Notes",
        "filename": "mit_804_course_notes.pdf",
        "description": "Complete lecture notes for MIT 8.04 Quantum Physics I",
        "file_type": "pdf",
    },
    {
        "title": "Problem Set 1: Wave Functions",
        "filename": "pset1_wave_functions.pdf",
        "description": "Problems on wave functions and probability densities",
        "file_type": "pdf",
    },
    {
        "title": "Heisenberg Uncertainty Principle Reference Sheet",
        "filename": "uncertainty_principle_ref.pdf",
        "description": "Quick reference for the uncertainty principle",
        "file_type": "pdf",
    },
    {
        "title": "Schrodinger Equation Cheat Sheet",
        "filename": "schrodinger_cheatsheet.pdf",
        "description": "Summary of time-dependent and time-independent Schrodinger equations",
        "file_type": "pdf",
    },
    {
        "title": "Harmonic Oscillator Detailed Solutions",
        "filename": "harmonic_oscillator_solutions.pdf",
        "description": "Complete analytical solutions for the quantum harmonic oscillator",
        "file_type": "pdf",
    },
    {
        "title": "Dirac Notation Guide",
        "filename": "dirac_notation_guide.pdf",
        "description": "Comprehensive guide to bra-ket notation",
        "file_type": "pdf",
    },
    {
        "title": "Spin and Angular Momentum Reference",
        "filename": "spin_angular_momentum.pdf",
        "description": "Reference for spin-1/2 systems and angular momentum",
        "file_type": "pdf",
    },
    {
        "title": "Bell Inequalities and Entanglement",
        "filename": "bell_inequalities.pdf",
        "description": "Mathematical treatment of Bell inequalities and entanglement",
        "file_type": "pdf",
    },
]


async def seed(session: AsyncSession) -> None:
    # Seed course
    course = Course(**COURSE)
    session.add(course)
    await session.flush()

    # Seed videos
    db_videos: list[Video] = []
    for v in VIDEOS:
        topics = v.pop("topics")
        video = Video(**v, course_id=course.id, topics_json=json.dumps(topics))
        session.add(video)
        await session.flush()
        db_videos.append(video)
        v["topics"] = topics

    # Seed users with progress and enrollment
    for i, u in enumerate(USERS):
        user = User(**u, password_hash=hash_password("pass1234"))
        session.add(user)
        await session.flush()

        # Enroll all demo users in the course
        session.add(Enrollment(user_id=user.id, course_id=course.id))

        videos_reached = min(i + 2, len(db_videos))
        for j, video in enumerate(db_videos[:videos_reached]):
            if j < videos_reached - 1:
                watched_until = float(video.duration)
                completed = True
            else:
                watched_until = float(
                    random.randint(int(video.duration * 0.1), int(video.duration * 0.85))
                )
                completed = False
            session.add(
                VideoProgress(
                    user_id=user.id,
                    video_id=video.id,
                    watched_until=watched_until,
                    completed=completed,
                )
            )

    # Seed resources
    for r in RESOURCES:
        session.add(Resource(**r))

    await session.commit()
    logger.info(
        "Seeded {} course, {} videos, {} users, {} resources",
        1,
        len(db_videos),
        len(USERS),
        len(RESOURCES),
    )


async def run_seed() -> None:
    engine = get_engine()
    async with engine.begin() as conn:
        import app.db.models  # noqa: F401
        from app.db.base import Base  # noqa: F401

        await conn.run_sync(Base.metadata.create_all)

    async with get_sessionmaker()() as session:
        from sqlalchemy import select

        result = await session.execute(select(User).limit(1))
        if result.scalar_one_or_none() is not None:
            logger.info("Database already seeded, skipping")
            return
        await seed(session)


if __name__ == "__main__":
    asyncio.run(run_seed())
