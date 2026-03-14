const form = document.getElementById("console-form");
const projectNameInput = document.getElementById("project-name");
const ideaInput = document.getElementById("idea-input");
const runButton = document.getElementById("run-button");
const errorBanner = document.getElementById("error-banner");
const scenarioErrorBanner = document.getElementById("scenario-error-banner");

const simulationForm = document.getElementById("simulation-form");
const scenarioQuestionInput = document.getElementById("scenario-question");
const scenarioBudgetInput = document.getElementById("scenario-budget");
const scenarioHeadcountInput = document.getElementById("scenario-headcount");
const scenarioRunButton = document.getElementById("scenario-run-button");

const placeholderCard = document.getElementById("placeholder-card");
const strategyCard = document.getElementById("strategy-card");
const prdCard = document.getElementById("prd-card");
const analyticsCard = document.getElementById("analytics-card");
const orgCard = document.getElementById("org-card");

const strategyIcp = document.getElementById("strategy-icp");
const strategyProblem = document.getElementById("strategy-problem");
const strategyPositioning = document.getElementById("strategy-positioning");
const strategyMonetization = document.getElementById("strategy-monetization");
const strategyRisks = document.getElementById("strategy-risks");

const prdSubtitle = document.getElementById("prd-subtitle");
const prdTitle = document.getElementById("prd-title");
const prdConstraintsWrap = document.getElementById("prd-constraints-wrap");
const prdConstraints = document.getElementById("prd-constraints");
const featureList = document.getElementById("feature-list");

const metricTotalPoints = document.getElementById("metric-total-points");
const metricCompletedPoints = document.getElementById("metric-completed-points");
const metricVelocity = document.getElementById("metric-velocity");
const metricRemaining = document.getElementById("metric-remaining");

const orgPortfolioLoad = document.getElementById("org-portfolio-load");
const orgRiskSignals = document.getElementById("org-risk-signals");
const orgExecutiveNote = document.getElementById("org-executive-note");

function setLoading(isLoading) {
  runButton.disabled = isLoading || !ideaInput.value.trim();
  runButton.textContent = isLoading ? "Planning..." : "Generate strategy & PRD";
}

ideaInput.addEventListener("input", () => {
  setLoading(false);
});

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const idea = ideaInput.value.trim();
  if (!idea) return;

  const projectName = projectNameInput.value.trim() || "New Strategic Initiative";

  errorBanner.style.display = "none";
  errorBanner.textContent = "";
  setLoading(true);

  try {
    const response = await fetch("http://localhost:8000/api/v1/planning/idea-to-execution", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        project: {
          name: projectName
        },
        idea
      })
    });

    if (!response.ok) {
      throw new Error(`Request failed with status ${response.status}`);
    }

    const data = await response.json();
    renderResult(data);
  } catch (error) {
    console.error(error);
    errorBanner.textContent = error instanceof Error ? error.message : "Unknown error";
    errorBanner.style.display = "block";
  } finally {
    setLoading(false);
  }
});

function renderResult(data) {
  placeholderCard.style.display = "none";
  strategyCard.style.display = "block";
  prdCard.style.display = "block";
  analyticsCard.style.display = "block";
  orgCard.style.display = "block";

  const strategy = data.strategy || {};

  strategyIcp.textContent = strategy.icp || "Will be refined with more context.";
  strategyProblem.textContent = strategy.problem_statement || "High-level problem to solve.";
  strategyPositioning.textContent = strategy.positioning || "How this should be positioned in the market.";
  strategyMonetization.textContent =
    strategy.monetization_model || "Initial thoughts on pricing / business model.";
  strategyRisks.textContent = strategy.key_risks || "Risks and unknowns to validate early.";

  prdTitle.textContent = data.prd?.title || "";
  prdSubtitle.textContent =
    data.prd?.goals || "Draft product requirements derived from strategy.";

  if (data.prd?.constraints) {
    prdConstraints.textContent = data.prd.constraints;
    prdConstraintsWrap.style.display = "block";
  } else {
    prdConstraintsWrap.style.display = "none";
  }

  featureList.innerHTML = "";
  const features = Array.isArray(data.features) ? data.features : [];
  if (features.length === 0) {
    const li = document.createElement("li");
    li.className = "muted";
    li.textContent = "No features defined yet.";
    featureList.appendChild(li);
  } else {
    features.forEach((feature) => {
      const li = document.createElement("li");
      li.className = "feature-item";

      const header = document.createElement("div");
      header.className = "feature-header";

      const nameSpan = document.createElement("span");
      nameSpan.className = "feature-name";
      nameSpan.textContent = feature.name;
      header.appendChild(nameSpan);

      if (feature.is_mvp) {
        const badge = document.createElement("span");
        badge.className = "badge";
        badge.textContent = "MVP";
        header.appendChild(badge);
      }

      li.appendChild(header);

      if (feature.description) {
        const desc = document.createElement("p");
        desc.className = "muted";
        desc.textContent = feature.description;
        li.appendChild(desc);
      }

      featureList.appendChild(li);
    });
  }

  const analytics = (data.analytics_summary && data.analytics_summary.summary) || {};
  const forecasts = (data.analytics_summary && data.analytics_summary.forecasts) || {};
  metricTotalPoints.textContent =
    analytics.total_points !== undefined ? String(analytics.total_points) : "—";
  metricCompletedPoints.textContent =
    analytics.completed_points !== undefined ? String(analytics.completed_points) : "—";
  metricVelocity.textContent =
    analytics.velocity_points !== undefined ? String(analytics.velocity_points) : "—";
  metricRemaining.textContent =
    forecasts.remaining_points !== undefined ? String(forecasts.remaining_points) : "—";

  const totalPointsNum = Number(analytics.total_points || 0);
  const remainingNum = Number(forecasts.remaining_points || 0);
  const velocityNum = Number(analytics.velocity_points || 0);
  const risks = Array.isArray(data.risks) ? data.risks : [];

  orgPortfolioLoad.textContent = `${remainingNum} / ${totalPointsNum} points remaining`;
  orgRiskSignals.textContent =
    risks.length === 0 ? "No major risks flagged." : `${risks.length} risk(s) need attention.`;

  let note = "Current plan looks manageable. Monitor execution and validate assumptions soon.";
  if (remainingNum > totalPointsNum * 0.6) {
    note = "Heavy load ahead; consider narrowing scope or increasing capacity.";
  }
  if (velocityNum === 0 && totalPointsNum > 0) {
    note = "Velocity is currently zero; prioritise enabling the team and unblocking work.";
  }
  orgExecutiveNote.textContent = note;
}

function setScenarioLoading(isLoading) {
  scenarioRunButton.disabled = isLoading || !scenarioQuestionInput.value.trim();
  scenarioRunButton.textContent = isLoading ? "Running..." : "Run scenario";
}

scenarioQuestionInput.addEventListener("input", () => {
  setScenarioLoading(false);
});

simulationForm.addEventListener("submit", async (event) => {
  event.preventDefault();

  const question = scenarioQuestionInput.value.trim();
  if (!question) return;

  const budgetRaw = scenarioBudgetInput.value.trim();
  const headcountRaw = scenarioHeadcountInput.value.trim();

  const budget = budgetRaw === "" ? null : Number(budgetRaw);
  const headcount = headcountRaw === "" ? null : Number(headcountRaw);

  scenarioErrorBanner.style.display = "none";
  scenarioErrorBanner.textContent = "";
  setScenarioLoading(true);

  try {
    const response = await fetch("http://localhost:8000/api/v1/simulation/run", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        project: {
          name: projectNameInput.value.trim() || "New Strategic Initiative"
        },
        idea: ideaInput.value.trim(),
        scenario: {
          question,
          budget_change_percent: budget,
          headcount_change_percent: headcount
        }
      })
    });

    if (!response.ok) {
      throw new Error(`Simulation failed with status ${response.status}`);
    }

    const data = await response.json();
    renderScenarioResult(data);
  } catch (error) {
    console.error(error);
    scenarioErrorBanner.textContent =
      error instanceof Error ? error.message : "Unknown error while running scenario";
    scenarioErrorBanner.style.display = "block";
  } finally {
    setScenarioLoading(false);
  }
});

function renderScenarioResult(data) {
  const deltas = data.deltas || {};
  const narrative = data.narrative || "";

  alert(
    `Scenario results:\n\n` +
      `Base velocity: ${deltas.base_velocity ?? "—"}\n` +
      `New velocity: ${deltas.new_velocity ?? "—"}\n` +
      `Velocity delta: ${deltas.velocity_delta ?? "—"}\n\n` +
      narrative
  );
}

