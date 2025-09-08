from pathlib import Path
from typing import List, Optional
import traceback
import argparse


class ResumeProject:
    def __init__(self, title: str, keywords: List[str], bullet_points: List[str], project_url: Optional[str] = None, rep: Optional[int] = None):
        self.title = title
        self.keywords = keywords
        self.bullet_points = bullet_points
        self.project_url = project_url
        self.rep = rep
    
    def to_latex(self) -> str:
        keywords_str = ", ".join(kw.replace("#", "\\#") for kw in self.keywords)
        bullets = "\n".join(f"    \\item {bp}" for bp in self.bullet_points)
        url_line = f"\n    \\ResumeUrl{{{self.project_url}}}{{Project Repo}}" if self.project_url else ""
        return (
            f"\\resumeProject{{{self.title}}}{{{keywords_str}}}{{%\n"
            f"{bullets}{url_line}\n"
            f"}}"
        )
    def get_keywords(self) -> set[str]:
        return set(self.keywords)
    def get_rep(self) -> int:
        if self.rep == None:
            return 0
        else :
            return self.rep
    def __repr__(self) -> str:
        return f"ResumeProject(title={self.title}, rep={self.rep})"

# Define your generated projects
projects: list[ResumeProject] = [
    ResumeProject(
        title="eBPF JIT compiler port to Hybrid Morello Linux",
        keywords=["Arm64", "CHERI", "Linux", "C++"],
        bullet_points=["Configured a server to allow for testing and implementing Linux Kernel changes on emulated Morello hardware.",
                       "Fixed a current implementation of the JIT compiler by to allow for JIT'd BPF programs to make calls to Kfuncs and BPF helpers."
        ],
        project_url="https://github.com/bluebandit21/morello_ebpf",
        rep=5
    ),
    ResumeProject(
        title="Modeling Silent Data Corruptions in Floating Point Programs",
        keywords=["Formal Verification", "Ada", "z3", "SPARK"],
        bullet_points=["Designed various methods for modeling SDCs in floating point operations and subsequently verified that said methods produce expected behavior by using an automatic theorem prover.",
                       "Directly modeled SDCs using z3’s theory of bit-vectors."],
        project_url="https://github.com/R-uFu-s/FP_SDC"
        , rep=4
    ),
    ResumeProject(
        title="A Malware Study in the Roblox Ecosystem",
        keywords=["C#", ".NET", "Lua", "Digital Forensics", "Malware Analysis"],
        bullet_points=["Wrote a scraper to flag thousands of suspicious Model scripts from the Roblox toolbox API based on malware fingerprints.",
                       "Designed and implemented a Studio plugin to flag suspicious scripts in the Roblox Studio editor."],
        project_url="https://github.com/Erikzhou2021/CSE_588"
        , rep=5
    ),
    ResumeProject(
        title="Application of Machine Learning to MMA match prediction",
        keywords=["Python", "Machine Learning", "Jupyter Notebook"],
        bullet_points=["Developed a LSTM machine learning model to predict the outcome of MMA matches using data scraped from UFC.com.",
                       "Successfully boosted prediction accuracy to over 60% with custom feature engineering"],
        project_url="https://github.com/ajkapala21/EECS592"
        , rep=5
    ),
    ResumeProject(
        title="End-to-End Compiler for Oatv2",
        keywords=["Ocaml", "Compilers", "x86-64", "Assembly"],
        bullet_points=["Developed an end-to-end compiler for the Oatv2 programming language, which consisted of a lexer, "\
                       "parser, type checker, code generator, assembler, linker, with dataflow analysis and optimizations."],
        project_url="https://github.com/R-uFu-s/hw3_483/",
        rep=4
    ),
    ResumeProject(
        title="Forward Layer implementation for FFNN",
        keywords=["CUDA", "C++", "Machine Learning"],
        bullet_points=["Implemented an optimized forward layer for a feedforward neural network in CUDA by utilizing loop unrolling, CUDA streams, "\
                       "and shared memory matrix multiplication algorithms."],
        project_url="https://github.com/R-uFu-s/eecs471proj",
        rep=3
    ),
    ResumeProject(
        title="Custom Thread Library with Synchronization Primitives",
        keywords=["C++", "Concurrency", "Operating Systems"],
        bullet_points=["Implemented a custom thread library in C++ that supports thread creation, joining, exiting, and yielding.",
                       "Implemented synchronization primitives such as mutexes and condition variables"],
        project_url=None,
        rep=4
    ),
    ResumeProject(
        title="Virtual Memory Pager",
        keywords=["C++", "Operating Systems", "Virtual Memory"],
        bullet_points=["Implemented a virtual memory pager in C++ that supported LRU replacement and file-backed pages"],
        project_url=None,
        rep=4
    ),
    ResumeProject(
        title="Sharded Key-Value Store Protocol Verification",
        keywords=["Distributed Systems", "Formal Verification", "Dafny"],
        bullet_points=["Proved the safety of a sharded key-value store protocol using the Dafny verification tool.",
                       "Verified the protocol's guarantees of fullness and disjointness of shards."],
        project_url="https://github.com/jzemgulys/p2-shardkeyvalstore",
        rep=4
    ),
    ResumeProject(
        title="Chess.com chrome extension",
        keywords=["Typescript", "React", "SQL", "HTML", "CSS", "Voice Recognition", "JIRA"],
        bullet_points=["Developed a Chrome extension for Chess.com that reads the current board state to support visually impaired players.",
                       "Implemented voice commands to allow players to make moves using voice recognition by utilizing the Levenshtein distance algorithm."],
        project_url="https://github.com/enigmatic-bacon/ChessChromeExtension",
        rep=4
    ),
    ResumeProject(
        title="Search Engine with PageRank and Inverted Index",
        keywords=["Python", "Flask", "React", "AWS", "SQL", "Typescript"],
        bullet_points=["Implemented a search engine that incorporated text analysis (tf-idf), an inverted index piplline (map-reduce), and the PageRank algorithm to rank documents",
                       "Deployed the search engine on AWS using Flask and React."],
        project_url="https://github.com/R-uFu-s/p5-searcheng",
        rep=4
    ),
    ResumeProject(
        title="Social Media Blog",
        keywords=["SpringBoot", "Java", "React", "SQL", "AWS", "Angular"],
        bullet_points=["Developed a social media blog application that allows users to create, read, update, and delete posts.",
                       "Implemented the REST API, database interactions, and security features using Spring Boot"],
        project_url=None,
        rep=3
    ),
    ResumeProject(
        title="VoterDex - A Web App for Voter Information",
        keywords=["Django", "Python", "React", "SQL", "AWS", "Selenium"],
        bullet_points=["Developed scraping scripts with selenium to gather information on state, city, and county proposals given a user's address.",
                       "Created a web application using Django and React to display the gathered information to users."],
        project_url=None,
        rep=2
    ),
]

def get_projects(keywords: set[str], num_projects=2) -> list[ResumeProject]:
    keywords = set(keywords)
    p = []
    for project in projects:
        if project.get_keywords().intersection(keywords):
            #print(project.get_keywords)
            p.append(project)
    p.sort(key=lambda x: x.get_rep(), reverse=True)
    if len(p) == 0:
        raise ValueError("No projects found with the given keywords")
    return p[:num_projects]

def get_projects_by_titles(titles: set[str], num_projects=2) -> list[ResumeProject]:
    titles = set(titles)
    p = []
    for project in projects:
        if project.title in titles:
            p.append(project)
    p.sort(key=lambda x: x.get_rep(), reverse=True)
    if len(p) == 0:
        raise ValueError("No projects found with the given titles")
    return p[:num_projects]

# try:
#     print(get_projects(set(["C#", "Machine Learning"]), num_projects=3))
# except Exception as e:
#     traceback.print_exc()


# Parse command-line arguments
parser = argparse.ArgumentParser(description="Generate a project block for the resume.")
parser.add_argument("-k", "--keywords", type=str, help="Comma-separated keywords to filter projects.")
parser.add_argument("-n", "--num_projects", type=int, default=2, help="Number of projects to include in the resume.")
parser.add_argument("-o", "--output", type=str, default="new_resume", help="Output dir for the generated LaTeX code.")
parser.add_argument("-t", "--titles", type=str, help="Comma-separated titles of projects to include in the resume.")
parser.add_argument("--list_keywords", action="store_true", help="List all unique keywords from the projects.")

args = parser.parse_args()

if args.list_keywords:
    all_keywords = set(kw for project in projects for kw in project.keywords)
    print("Available keywords:", ", ".join(sorted(all_keywords)))
    exit(0)

if not args.keywords and not args.titles:
    print("Error: Please provide keywords or titles using the -k flag or use --list_keywords to see available keywords.")
    exit(1)

if args.keywords and args.titles:
    print("Error: Please provide either keywords or titles, not both.")
    exit(1)

if args.keywords:
    keywords = set(kw.strip() for kw in args.keywords.split(",") if kw.strip())
    try:
        selected_projects = get_projects(keywords, num_projects=args.num_projects)
        project_block = "\n".join(project.to_latex() for project in selected_projects)
        print("Generated LaTeX project block:")
        print(project_block)
    except ValueError as e:
        print(e)
elif args.titles:
    titles = set(title.strip() for title in args.titles.split(",") if title.strip())
    print(titles)
    try:
        selected_projects = get_projects_by_titles(titles, num_projects=args.num_projects)
        project_block = "\n".join(project.to_latex() for project in selected_projects)
        print("Generated LaTeX project block:")
        print(project_block)
    except ValueError as e:
        print(e)

# Read template
template = Path("resume-template.tex").read_text(encoding="utf-8")

# Insert between markers
before, _, rest = template.partition("% PROJECTS_START")
_, _, after = rest.partition("% PROJECTS_END")

new_resume = before + "% PROJECTS_START\n" + project_block + "\n% PROJECTS_END" + after

# make output directory if it doesn't exist
output_dir = Path("resumes").joinpath(args.output)
output_dir.mkdir(parents=True, exist_ok=True)

# Write output
output_path = output_dir.joinpath("resume.tex")
output_path.write_text(new_resume, encoding="utf-8")


output_pdf_name = "Andrew_Mahler_Resume"

# compile the latex file
import subprocess
# copy resume.cls to output directory
resume_cls_path = Path("resume.cls")
if resume_cls_path.exists():
    resume_cls_dest = output_dir.joinpath("resume.cls")
    resume_cls_dest.write_text(resume_cls_path.read_text(encoding="utf-8"), encoding="utf-8")
subprocess.run(["xelatex", f"-jobname={output_pdf_name}","resume.tex"], cwd=output_dir, check=True)
