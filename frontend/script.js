// =========================================
// ELEMENTS
// =========================================

const csvFile = document.getElementById("csvFile");
const analyzeBtn = document.getElementById("analyzeBtn");
const statusMessage = document.getElementById("statusMessage");
const dashboard = document.getElementById("dashboard");

let returnReasonsChart = null;
let categoryChart = null;
let currentAnalysis = null;


// =========================================
// ANALYZE DATASET
// =========================================

analyzeBtn.addEventListener("click", async () => {

    const file = csvFile.files[0];

    if (!file) {
        statusMessage.textContent =
            "Please select a CSV file first.";
        return;
    }

    if (!file.name.toLowerCase().endsWith(".csv")) {
        statusMessage.textContent =
            "Please upload a CSV file.";
        return;
    }

    statusMessage.textContent =
        "Analyzing dataset... Please wait.";

    analyzeBtn.disabled = true;

    const formData = new FormData();
    formData.append("file", file);

    try {

        const response = await fetch(
            "https://returniq-m2up.onrender.com/analyze",
            {
                method: "POST",
                body: formData
            }
        );

        const result = await response.json();

        console.log("ReturnIQ API Response:", result);

        if (!response.ok || !result.success) {

            throw new Error(
                result.error ||
                "Something went wrong while analyzing the dataset."
            );
        }

        currentAnalysis = result.analysis;

        displayDashboard(result);

        statusMessage.textContent =
            "Analysis completed successfully!";

    } catch (error) {

        console.error("ReturnIQ Error:", error);

        statusMessage.textContent =
            "Error: " + error.message;

    } finally {

        analyzeBtn.disabled = false;

    }

});


// =========================================
// DISPLAY DASHBOARD
// =========================================

function displayDashboard(result) {

    if (dashboard) {
        dashboard.classList.remove("hidden");
    }

    const analysis = result.analysis;

    if (!analysis) {
        console.error("No analysis returned.");
        return;
    }


    // =====================================
    // KPI CARDS
    // =====================================

    setText(
        "totalReturns",
        analysis.total_returns
    );

    setText(
        "totalReturnValue",
        formatCurrency(
            analysis.total_return_value
        )
    );

    setText(
        "averageReturnValue",
        formatCurrency(
            analysis.average_return_value
        )
    );

    setText(
        "uniqueCustomers",
        analysis.unique_customers
    );


    // =====================================
    // CHARTS
    // =====================================

    createReturnReasonsChart(
        analysis.return_reasons || {}
    );

    createCategoryChart(
        analysis.returns_by_category || {}
    );


    // =====================================
    // PRODUCT RISKS
    // =====================================

    displayProductRisks(
        result.product_risks || []
    );


    // =====================================
    // ROOT CAUSES
    // =====================================

    displayRootCauses(
        result.root_causes || []
    );


    // =====================================
    // RECOMMENDATIONS
    // =====================================

    displayRecommendations(
        result.recommendations || []
    );


    // =====================================
    // CUSTOMER RISK
    // =====================================

    displaySuspiciousCustomers(
        result.suspicious_customers || []
    );


    // =====================================
    // IMPACT SIMULATOR
    // =====================================

    updateImpactSimulator(20);


    // =====================================
    // AI INSIGHTS
    // =====================================

    displayAIInsights(
        result.ai_insights
    );
}


// =========================================
// SAFE TEXT UPDATE
// =========================================

function setText(id, value) {

    const element = document.getElementById(id);

    if (!element) {
        console.warn(
            `ReturnIQ: Element #${id} not found.`
        );
        return;
    }

    element.textContent = value;
}


// =========================================
// RETURN REASONS CHART
// =========================================

function createReturnReasonsChart(data) {

    const canvas =
        document.getElementById(
            "returnReasonsChart"
        );

    if (!canvas) {
        console.warn(
            "ReturnIQ: #returnReasonsChart not found."
        );
        return;
    }

    if (typeof Chart === "undefined") {
        console.error(
            "Chart.js is not loaded."
        );
        return;
    }

    if (returnReasonsChart) {
        returnReasonsChart.destroy();
    }

    returnReasonsChart = new Chart(
        canvas,
        {
            type: "doughnut",

            data: {
                labels: Object.keys(data),

                datasets: [
                    {
                        data: Object.values(data)
                    }
                ]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        position: "bottom"
                    }
                }
            }
        }
    );
}


// =========================================
// CATEGORY CHART
// =========================================

function createCategoryChart(data) {

    const canvas =
        document.getElementById(
            "categoryChart"
        );

    if (!canvas) {
        console.warn(
            "ReturnIQ: #categoryChart not found."
        );
        return;
    }

    if (typeof Chart === "undefined") {
        console.error(
            "Chart.js is not loaded."
        );
        return;
    }

    if (categoryChart) {
        categoryChart.destroy();
    }

    categoryChart = new Chart(
        canvas,
        {
            type: "bar",

            data: {
                labels: Object.keys(data),

                datasets: [
                    {
                        label: "Number of Returns",
                        data: Object.values(data)
                    }
                ]
            },

            options: {
                responsive: true,
                maintainAspectRatio: false,

                plugins: {
                    legend: {
                        display: false
                    }
                },

                scales: {
                    y: {
                        beginAtZero: true,

                        ticks: {
                            precision: 0
                        }
                    }
                }
            }
        }
    );
}


// =========================================
// PRODUCT RISK CENTER
// =========================================

function displayProductRisks(risks) {

    const container =
        document.getElementById(
            "productRisks"
        );

    if (!container) {
        console.warn(
            "ReturnIQ: #productRisks not found in HTML."
        );
        return;
    }

    container.innerHTML = "";

    if (!risks || risks.length === 0) {

        container.innerHTML = `
            <p>No product risk data available.</p>
        `;

        return;
    }


    // Top 6 highest-risk products
    const topRisks =
        risks
            .slice()
            .sort(
                (a, b) =>
                    Number(b.risk_score || 0) -
                    Number(a.risk_score || 0)
            )
            .slice(0, 6);


    topRisks.forEach(product => {

        const card =
            document.createElement("div");

        const riskLevel =
            String(
                product.risk_level || "LOW"
            ).toLowerCase();


        card.className =
            `risk-card ${riskLevel}`;


        card.innerHTML = `

            <div class="risk-card-top">

                <div>

                    <h3>
                        ${escapeHTML(
                            product.product
                        )}
                    </h3>

                    <span class="risk-badge">
                        ${escapeHTML(
                            product.risk_level
                        )}
                    </span>

                </div>


                <div class="risk-score">

                    <strong>
                        ${product.risk_score}
                    </strong>

                    <span>/ 100</span>

                </div>

            </div>


            <div class="risk-details">

                <div>
                    <span>Returns</span>

                    <strong>
                        ${product.return_count}
                    </strong>
                </div>


                <div>
                    <span>Defective</span>

                    <strong>
                        ${product.defective_percentage ?? 0}%
                    </strong>
                </div>


                <div>

                    <span>
                        Financial Impact
                    </span>

                    <strong>
                        ${formatCurrency(
                            product.financial_impact
                        )}
                    </strong>

                </div>

            </div>


            <div class="risk-reason">

                <span>
                    Primary reason
                </span>

                <strong>
                    ${escapeHTML(
                        product.primary_reason
                    )}
                </strong>

            </div>

        `;

        container.appendChild(card);

    });
}


// =========================================
// ROOT CAUSE ANALYSIS
// =========================================

function displayRootCauses(rootCauses) {

    const container =
        document.getElementById(
            "rootCauses"
        );

    if (!container) {
        console.warn(
            "ReturnIQ: #rootCauses not found in HTML."
        );
        return;
    }

    container.innerHTML = "";

    if (!rootCauses || rootCauses.length === 0) {

        container.innerHTML = `
            <p>No root cause data available.</p>
        `;

        return;
    }


    rootCauses.forEach(cause => {

        const card =
            document.createElement("div");

        card.className =
            "root-cause-card";


        const products =
            cause.affected_products || [];


        const productTags =
            products
                .map(product => `
                    <span class="product-tag">
                        ${escapeHTML(product)}
                    </span>
                `)
                .join("");


        card.innerHTML = `

            <h3>
                ${escapeHTML(
                    cause.category
                )}
            </h3>


            <div class="root-cause-meta">

                ${cause.return_count}
                returns

            </div>


            <div class="root-cause-main">

                <span>
                    Dominant return reason
                </span>

                <strong>
                    ${escapeHTML(
                        cause.primary_reason
                    )}
                </strong>

            </div>


            <div class="root-cause-stats">

                <div class="root-cause-stat">

                    <span>
                        Reason Share
                    </span>

                    <strong>
                        ${cause.primary_reason_percentage}%
                    </strong>

                </div>


                <div class="root-cause-stat">

                    <span>
                        Financial Impact
                    </span>

                    <strong>
                        ${formatCurrency(
                            cause.financial_impact
                        )}
                    </strong>

                </div>

            </div>


            <div class="affected-products">

                <span>
                    Most affected products
                </span>

                <div class="product-tags">

                    ${productTags}

                </div>

            </div>

        `;

        container.appendChild(card);

    });
}


// =========================================
// RECOMMENDATIONS
// =========================================

function displayRecommendations(
    recommendations
) {

    const container =
        document.getElementById(
            "recommendations"
        );

    if (!container) {
        console.warn(
            "ReturnIQ: #recommendations not found in HTML."
        );
        return;
    }

    container.innerHTML = "";


    if (
        !recommendations ||
        !Array.isArray(recommendations) ||
        recommendations.length === 0
    ) {

        container.innerHTML = `
            <p>
                No recommendations available.
            </p>
        `;

        return;
    }


    recommendations.forEach(
        recommendation => {

            const card =
                document.createElement("div");

            card.className =
                "recommendation-card";


            const priority =
                String(
                    recommendation.priority || "MEDIUM"
                ).toLowerCase();


            card.innerHTML = `

                <span class="
                    priority-badge
                    ${priority}
                ">

                    ${escapeHTML(
                        recommendation.priority
                    )}

                </span>


                <div class="
                    recommendation-content
                ">

                    <h3>
                        ${escapeHTML(
                            recommendation.issue
                        )}
                    </h3>

                    <p>
                        ${escapeHTML(
                            recommendation.action
                        )}
                    </p>

                </div>

            `;


            container.appendChild(card);

        }
    );
}


// =========================================
// CUSTOMER RISK
// =========================================

function displaySuspiciousCustomers(
    customers
) {

    const container =
        document.getElementById(
            "suspiciousCustomers"
        );

    if (!container) {
        console.warn(
            "ReturnIQ: #suspiciousCustomers not found."
        );
        return;
    }

    container.innerHTML = "";


    if (
        !customers ||
        customers.length === 0
    ) {

        container.innerHTML = `
            <p>
                No suspicious activity detected.
            </p>
        `;

        return;
    }


    customers.forEach(customer => {

        const card =
            document.createElement("div");

        card.className =
            "customer-risk-card";


        card.innerHTML = `

            <h3>
                Customer
                ${escapeHTML(
                    customer.customer_id
                )}
            </h3>


            <p>
                ${escapeHTML(
                    customer.reason
                )}
            </p>


            <div class="
                customer-return-count
            ">

                ${customer.return_count}
                returns detected

            </div>

        `;


        container.appendChild(card);

    });
}


// =========================================
// IMPACT SIMULATOR
// =========================================

const reductionSlider =
    document.getElementById(
        "reductionSlider"
    );


const reductionValue =
    document.getElementById(
        "reductionValue"
    );


if (reductionSlider) {

    reductionSlider.addEventListener(
        "input",
        () => {

            const percentage =
                Number(
                    reductionSlider.value
                );

            updateImpactSimulator(
                percentage
            );

        }
    );

}


function updateImpactSimulator(
    reductionPercentage
) {

    if (!currentAnalysis) {
        return;
    }


    const totalReturns =
        Number(
            currentAnalysis.total_returns
        );


    const totalValue =
        Number(
            currentAnalysis.total_return_value
        );


    const returnsAvoided =
        Math.round(
            totalReturns *
            reductionPercentage /
            100
        );


    const valuePreserved =
        totalValue *
        reductionPercentage /
        100;


    if (reductionValue) {

        reductionValue.textContent =
            `${reductionPercentage}%`;

    }


    setText(
        "returnsAvoided",
        returnsAvoided
    );


    setText(
        "valuePreserved",
        formatCurrency(
            valuePreserved
        )
    );
}


// =========================================
// AI INSIGHTS
// =========================================

function displayAIInsights(
    insights
) {

    const container =
        document.getElementById(
            "aiInsights"
        );

    if (!container) {
        console.warn(
            "ReturnIQ: #aiInsights not found."
        );
        return;
    }


    if (!insights) {

        container.innerHTML = `
            <p>
                No AI insights were generated.
            </p>
        `;

        return;
    }


    let html =
        escapeHTML(insights);


    // Markdown headings
    html =
        html.replace(
            /^---$/gm,
            ""
        );


    html =
        html.replace(
            /^###\s*(.*?)$/gm,
            "<h3>$1</h3>"
        );


    html =
        html.replace(
            /^##\s*(.*?)$/gm,
            "<h2>$1</h2>"
        );


    // Bold
    html =
        html.replace(
            /\*\*(.*?)\*\*/g,
            "<strong>$1</strong>"
        );


    // Bullets
    html =
        html.replace(
            /^\s*\*\s+(.*?)$/gm,
            "<li>$1</li>"
        );


    // Numbered lists
    html =
        html.replace(
            /^\s*\d+\.\s+(.*?)$/gm,
            "<li>$1</li>"
        );


    // Wrap groups of list items
    html =
        html.replace(
            /(<li>.*?<\/li>\s*)+/gs,
            "<ul>$&</ul>"
        );


    const lines =
        html
            .split("\n")
            .map(line => line.trim())
            .filter(
                line => line !== ""
            );


    let finalHTML = "";


    lines.forEach(line => {

        if (
            line.startsWith("<h2>") ||
            line.startsWith("<h3>") ||
            line.startsWith("<ul>") ||
            line.startsWith("</ul>")
        ) {

            finalHTML += line;

        } else {

            finalHTML +=
                `<p>${line}</p>`;

        }

    });


    container.innerHTML =
        finalHTML;
}


// =========================================
// CURRENCY FORMATTER
// =========================================

function formatCurrency(value) {

    const number =
        Number(value) || 0;


    return new Intl.NumberFormat(
        "en-IN",
        {
            style: "currency",
            currency: "INR",
            maximumFractionDigits: 0
        }
    ).format(number);
}


// =========================================
// BASIC HTML SAFETY
// =========================================

function escapeHTML(value) {

    if (
        value === null ||
        value === undefined
    ) {
        return "";
    }


    return String(value)
        .replace(
            /&/g,
            "&amp;"
        )
        .replace(
            /</g,
            "&lt;"
        )
        .replace(
            />/g,
            "&gt;"
        )
        .replace(
            /"/g,
            "&quot;"
        )
        .replace(
            /'/g,
            "&#039;"
        );
}