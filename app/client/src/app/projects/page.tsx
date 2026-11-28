import type { ReactNode } from "react";

import { FeaturedProjectCard, ProjectCard } from "@/components/prototype-ui";
import { getProjects, type Project } from "@/lib/site-content";

export const dynamic = "force-dynamic";

function ProjectGroup({ children, title }: { children: ReactNode; title: string }) {
  return (
    <div className="project-group">
      <div className="project-group-head">
        <h2 className="project-group-title">{title}</h2>
      </div>
      {children}
    </div>
  );
}

function ProjectGrid({ projects }: { projects: Project[] }) {
  return (
    <div className={`project-grid${projects.length % 2 === 0 ? " is-two-column" : ""}`}>
      {projects.map((project, index) => (
        <ProjectCard delay={(index % 3) * 100} key={project.slug} project={project} />
      ))}
    </div>
  );
}

export default async function ProjectsPage() {
  const projects = await getProjects();
  const featured = projects.filter((project) => project.tier === "featured");
  const other = projects.filter((project) => project.tier !== "featured");
  const liveCount = projects.filter((project) => project.live_url).length;
  const repoCount = projects.filter((project) => project.repo_url).length;

  return (
    <div className="page-wrapper">
      <section className="section">
        <div className="container">
          <div className="section-label">Projects</div>
          <h1 className="section-title">Things I&apos;ve built and shipped.</h1>
          <p className="section-sub">
            AI agents and an AI website generator, three years on Microsoft&apos;s Azure AI front end, and full-stack
            products running live, from an online shop to a hackathon app built in 33 hours.
          </p>
          <div className="project-stats">
            <span>
              <strong>{projects.length}</strong>projects
            </span>
            <span>
              <strong>{liveCount}</strong>live demos
            </span>
            <span>
              <strong>{repoCount}</strong>public repos
            </span>
          </div>

          {featured.length > 0 ? (
            <ProjectGroup title="Pinned">
              <div className="project-featured-list">
                {featured.map((project, index) => (
                  <FeaturedProjectCard key={project.slug} project={project} reversed={index % 2 === 1} />
                ))}
              </div>
            </ProjectGroup>
          ) : null}

          {other.length > 0 ? (
            <ProjectGroup title={featured.length > 0 ? "More projects" : "All projects"}>
              <ProjectGrid projects={other} />
            </ProjectGroup>
          ) : null}

        </div>
      </section>
    </div>
  );
}
