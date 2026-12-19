
const express = require("express");
const supabase = require("./supabase");

const app = express();

app.use(express.json());

// Home API
app.get("/", (req, res) => {
    res.send("Competitive Analysis Backend is Running!");
});

// Save business information
app.post("/api/business", async (req, res) => {
    try {
        const { businessName, domain, location, goal } = req.body;

        if (!businessName || !domain || !location) {
            return res.status(400).json({
                message: "Business name, domain and location are required"
            });
        }

        const { data, error } = await supabase
            .from("businesses")
            .insert([
                {
                    business_name: businessName,
                    domain: domain,
                    location: location,
                    goal: goal
                }
            ])
            .select();

        if (error) {
            throw error;
        }

        res.status(201).json({
            message: "Business saved successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);

        res.status(500).json({
            message: "Failed to save business"
        });
    }
});


// Get all saved businesses
app.get("/api/business", async (req, res) => {
    try {
        const { data, error } = await supabase
            .from("businesses")
            .select("*");

        if (error) {
            throw error;
        }

        res.status(200).json({
            message: "Businesses retrieved successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);

        res.status(500).json({
            message: "Failed to retrieve businesses"
        });
    }
});

app.get("/api/business/:id", async (req, res) => {
    try {
        const { id } = req.params;

        const { data, error } = await supabase
            .from("businesses")
            .select("*")
            .eq("id", id)
            .single();

        if (error) {
            if (error.code === "PGRST116") {
                return res.status(404).json({
                    message: "Business not found"
                });
            }
            throw error;
        }

        res.status(200).json({
            message: "Business retrieved successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);
        res.status(500).json({
            message: "Failed to retrieve business"
        });
    }
});


app.delete("/api/business/:id", async (req, res) => {
    try {
        const { id } = req.params;

        const { data, error } = await supabase
            .from("businesses")
            .delete()
            .eq("id", id)
            .select();

        if (error) {
            throw error;
        }

        if (!data || data.length === 0) {
            return res.status(404).json({
                message: "Business not found"
            });
        }

        res.status(200).json({
            message: "Business deleted successfully!"
        });

    } catch (error) {
        console.error(error.message);

        res.status(500).json({
            message: "Failed to delete business"
        });
    }
});

app.put("/api/business/:id", async (req, res) => {
    try {
        const { id } = req.params;
        const { businessName, domain, location, goal } = req.body;

        const { data, error } = await supabase
            .from("businesses")
            .update({
                business_name: businessName,
                domain: domain,
                location: location,
                goal: goal
            })
            .eq("id", id)
            .select();

        if (error) {
            throw error;
        }

        if (!data || data.length === 0) {
            return res.status(404).json({
                message: "Business not found"
            });
        }

        res.status(200).json({
            message: "Business updated successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);
        res.status(500).json({
            message: "Failed to update business"
        });
    }
});

 // Add competitor information
app.post("/api/competitors", async (req, res) => {
    try {
        const {
            businessId,
            competitorName,
            domain,
            location,
            website,
            description
        } = req.body;

        if (!businessId || !competitorName) {
            return res.status(400).json({
                message: "Business ID and competitor name are required"
            });
        }

        const { data, error } = await supabase
            .from("competitors")
            .insert([{
                business_id: businessId,
                competitor_name: competitorName,
                domain,
                location,
                website,
                description
            }])
            .select()
            .single();

        if (error) throw error;

        res.status(201).json({
            message: "Competitor saved successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);

        res.status(500).json({
            message: "Failed to save competitor"
        });
    }
});

app.get("/api/competitors/:businessId", async (req, res) => {
    try {
        const { businessId } = req.params;

        const { data, error } = await supabase
            .from("competitors")
            .select("*")
            .eq("business_id", businessId);

        if (error) throw error;

        res.status(200).json({
            message: "Competitors retrieved successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);

        res.status(500).json({
            message: "Failed to retrieve competitors"
        });
    }
});

app.post("/api/analyses", async (req, res) => {
    try {
        const { businessId } = req.body;

        if (!businessId) {
            return res.status(400).json({
                message: "Business ID is required"
            });
        }

        const { data, error } = await supabase
            .from("analyses")
            .insert([{
                business_id: businessId,
                status: "pending"
            }])
            .select()
            .single();

        if (error) throw error;

        res.status(201).json({
            message: "Analysis request created successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);

        res.status(500).json({
            message: "Failed to create analysis"
        });
    }
});

app.get("/api/analyses/:businessId", async (req, res) => {
    try {
        const { businessId } = req.params;

        const { data, error } = await supabase
            .from("analyses")
            .select("*")
            .eq("business_id", businessId)
            .order("created_at", { ascending: false });

        if (error) throw error;

        res.status(200).json({
            message: "Analyses retrieved successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);

        res.status(500).json({
            message: "Failed to retrieve analyses"
        });
    }
});

app.patch("/api/analyses/:id/result", async (req, res) => {
    try {
        const { id } = req.params;
        const { analysisResult, recommendations } = req.body;

        if (!analysisResult || !recommendations) {
            return res.status(400).json({
                message: "Analysis result and recommendations are required"
            });
        }

        const { data, error } = await supabase
            .from("analyses")
            .update({
                analysis_result: analysisResult,
                recommendations: recommendations,
                status: "completed"
            })
            .eq("id", id)
            .select()
            .single();

        if (error) throw error;

        res.status(200).json({
            message: "Analysis results saved successfully!",
            data: data
        });

    } catch (error) {
        console.error(error.message);

        res.status(500).json({
            message: "Failed to save analysis results"
        });
    }
});

const PORT = 5000;
// Trigger n8n analysis workflow
app.post("/api/business/:id/run-analysis", async (req, res) => {
    try {
        const { id } = req.params;

        // Get business details from Supabase
        const { data: business, error } = await supabase
            .from("businesses")
            .select("*")
            .eq("id", id)
            .single();

        if (error || !business) {
            return res.status(404).json({
                message: "Business not found"
            });
        }

        // Send business details to n8n
        const response = await fetch(process.env.N8N_WEBHOOK_URL, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                businessId: business.id,
                businessName: business.business_name,
                domain: business.domain,
                location: business.location,
                goal: business.goal
            })
        });

        const result = await response.text();

        if (!response.ok) {
            return res.status(502).json({
                message: "n8n request failed",
                details: result
            });
        }

        res.json({
            message: "Analysis workflow triggered successfully",
            n8nResponse: result
        });

    } catch (error) {
        console.error(error);

        res.status(500).json({
            message: "Failed to trigger workflow"
        });
    }
});

// Run Competitor Analysis using the Python Agent
app.post("/api/business/:id/competitor-analysis", async (req, res) => {
    try {
        const { id } = req.params;

        // 1. Retrieve the saved business from Supabase
        const { data: business, error } = await supabase
            .from("businesses")
            .select("*")
            .eq("id", id)
            .single();

        if (error || !business) {
            return res.status(404).json({
                message: "Business not found"
            });
        }

        // 2. Call the Python Competitor Agent
        const agentResponse = await fetch(
            "http://127.0.0.1:5001/analyze",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    business_name: business.business_name,
                    location: business.location
                })
            }
        );

        const agentResult = await agentResponse.json();

        if (!agentResponse.ok) {
            return res.status(502).json({
                message: "Competitor Agent failed",
                details: agentResult
            });
        }

        const report = agentResult.report;

        if (!report || !Array.isArray(report.competitors)) {
            return res.status(502).json({
                message: "Invalid competitor report"
            });
        }

        // 3. Save the analysis record
        const { data: analysis, error: analysisError } =
            await supabase
                .from("analyses")
                .insert([{
                    business_id: id,
                    status: "completed",
                    analysis_result: report,
                    recommendations: report.recommendations || []
                }])
                .select()
                .single();

        if (analysisError) throw analysisError;

        // 4. Save competitors linked to the business
        const competitorRows = report.competitors
            .filter(c => c.name && c.name.trim())
            .map(c => ({
                business_id: id,
                competitor_name: c.name.trim(),
                domain: business.domain,
                location: business.location,
                website: (c.source_urls || [])[0] || null,
                description: [
                    c.products?.length
                        ? "Products: " + c.products.join(", ") : "",
                    c.pricing?.length
                        ? "Pricing: " + c.pricing.join(", ") : "",
                    c.offers?.length
                        ? "Offers: " + c.offers.join(", ") : ""
                ].filter(Boolean).join("\\n") || null
            }));

        let savedCompetitors = [];

        if (competitorRows.length > 0) {
            const { data, error } = await supabase
                .from("competitors")
                .insert(competitorRows)
                .select();

            if (error) throw error;
            savedCompetitors = data;
        }

        // 5. Return results to the frontend
        res.status(200).json({
            message: "Competitor analysis completed successfully!",
            analysis: analysis,
            competitors: savedCompetitors,
            report: report
        });

    } catch (error) {
        console.error("Competitor analysis error:", error);

        res.status(500).json({
            message: "Competitor analysis failed",
            error: error.message
        });
    }
});

app.post("/api/business/:id/competitor-analysis", async (req, res) => {
    try {
        const { id } = req.params;

        // Get business details from Supabase
        const { data: business, error } = await supabase
            .from("businesses")
            .select("*")
            .eq("id", id)
            .single();

        if (error || !business) {
            return res.status(404).json({
                message: "Business not found"
            });
        }

        // Call Python Competitor Agent
        const agentResponse = await fetch("http://127.0.0.1:5001/analyze", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                business_name: business.business_name,
                location: business.location
            })
        });

        const agentResult = await agentResponse.json();

        if (!agentResponse.ok) {
            return res.status(502).json({
                message: "Competitor Agent failed",
                details: agentResult
            });
        }

        const report = agentResult.report;

        if (!report || !Array.isArray(report.competitors)) {
            return res.status(502).json({
                message: "Invalid competitor report"
            });
        }

        // Save competitor records
        const competitorRows = report.competitors
            .filter(c => c.name && c.name.trim())
            .map(c => ({
                business_id: id,
                competitor_name: c.name.trim(),
                domain: business.domain,
                location: business.location,
                website: c.source_urls?.[0] || null,
                description: [
                    c.products?.length
                        ? "Products: " + c.products.join(", ") : "",
                    c.pricing?.length
                        ? "Pricing: " + c.pricing.join(", ") : "",
                    c.offers?.length
                        ? "Offers: " + c.offers.join(", ") : ""
                ].filter(Boolean).join("\n") || null
            }));

        let savedCompetitors = [];

        if (competitorRows.length > 0) {
            const { data, error } = await supabase
                .from("competitors")
                .insert(competitorRows)
                .select();

            if (error) throw error;
            savedCompetitors = data;
        }

        // Save complete analysis report
        const { data: analysis, error: analysisError } = await supabase
            .from("analyses")
            .insert([{
                business_id: id,
                status: "completed",
                analysis_result: report,
                recommendations: report.recommendations || []
            }])
            .select()
            .single();

        if (analysisError) throw analysisError;

        res.status(200).json({
            message: "Competitor analysis completed successfully",
            report: report,
            competitors: savedCompetitors,
            analysis: analysis
        });

    } catch (error) {
        console.error("Competitor analysis error:", error);

        res.status(500).json({
            message: "Competitor analysis failed",
            error: error.message
        });
    }
});

// Run Business Gap Analysis using Python Agent
app.post("/api/business/:id/gap-analysis", async (req, res) => {
    try {
        const { id } = req.params;

        // 1. Get business details from Supabase
        const { data: business, error } = await supabase
            .from("businesses")
            .select("*")
            .eq("id", id)
            .single();

        if (error || !business) {
            return res.status(404).json({
                message: "Business not found"
            });
        }

        // 2. Get the latest competitor analysis
        const { data: analyses, error: analysisError } = await supabase
            .from("analyses")
            .select("analysis_result, created_at")
            .eq("business_id", id)
            .eq("status", "completed")
            .order("created_at", { ascending: false })
            .limit(10);

        if (analysisError) throw analysisError;

        const competitorAnalysis = analyses?.find(
            item => Array.isArray(item.analysis_result?.competitors)
        );

        if (!competitorAnalysis) {
            return res.status(400).json({
                message: "Please run competitor analysis first"
            });
        }

        // 3. Prepare business profile
        const businessProfile = {
            business_name: business.business_name,
            business_type: business.domain,
            location: business.location,
            goal: business.goal
        };

        // 4. Call Python Gap Analysis Agent
        const agentResponse = await fetch(
            "http://127.0.0.1:5002/analyze-gap",
            {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({
                    business_profile: businessProfile,
                    competitor_report: competitorAnalysis.analysis_result
                })
            }
        );

        const agentResult = await agentResponse.json();

        if (!agentResponse.ok) {
            return res.status(502).json({
                message: "Gap Analysis Agent failed",
                details: agentResult
            });
        }

        const gapReport = agentResult.report;

        // 5. Save Gap Analysis separately in Supabase
        const recommendations = [
            ...(gapReport.gaps || []).map(gap => gap.recommendation),
            ...(gapReport.opportunities || []).map(
                opportunity => opportunity.description
            )
        ];

        const { data: savedAnalysis, error: saveError } = await supabase
            .from("analyses")
            .insert([{
                business_id: id,
                status: "completed",
                analysis_result: gapReport,
                recommendations: recommendations
            }])
            .select()
            .single();

        if (saveError) throw saveError;

        // 6. Return results
        res.status(200).json({
            message: "Business Gap Analysis completed successfully!",
            analysis: savedAnalysis,
            report: gapReport
        });

    } catch (error) {
        console.error("Gap Analysis error:", error);

        res.status(500).json({
            message: "Gap Analysis failed",
            error: error.message
        });
    }
});

// ==========================================
// GROW MATE: TASK PLANNING + EXECUTION
// ==========================================

// Generate tasks from identified business gaps
app.post("/api/workflow/generate", async (req, res) => {
    try {
        const { identified_gaps } = req.body;

        if (!Array.isArray(identified_gaps) || !identified_gaps.length) {
            return res.status(400).json({
                status: "error",
                message: "Business gaps are required"
            });
        }

        // Step 1: Call Task Planning Agent
        const planningResponse = await fetch(
            "http://127.0.0.1:5003/generate-plan",
            {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ identified_gaps })
            }
        );

        const plan = await planningResponse.json();

        if (!planningResponse.ok) {
            throw new Error("Task Planning Agent failed");
        }

        // Step 2: Generate execution drafts
        const tasksWithDrafts = await Promise.all(
            (plan.tasks || []).map(async (task) => {
                const executionResponse = await fetch(
                    "http://127.0.0.1:5004/generate-output",
                    {
                        method: "POST",
                        headers: { "Content-Type": "application/json" },
                        body: JSON.stringify({
                            task: task.task,
                            approval_status: "Pending"
                        })
                    }
                );

                const draft = await executionResponse.json();

                return {
                    ...task,
                    execution_draft: draft.output || "",
                    approval_status: "Pending"
                };
            })
        );

        res.json({
            status: "success",
            message: "Task planning and execution drafts generated",
            total_tasks: tasksWithDrafts.length,
            tasks: tasksWithDrafts
        });

    } catch (error) {
        console.error("Workflow error:", error.message);
        res.status(500).json({
            status: "error",
            message: error.message
        });
    }
});


// Execute an approved task
app.post("/api/workflow/execute", async (req, res) => {
    try {
        const { task, approval_status } = req.body;

        const response = await fetch(
            "http://127.0.0.1:5004/execute",
            {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ task, approval_status })
            }
        );

        const result = await response.json();
        res.status(response.status).json(result);

    } catch (error) {
        res.status(500).json({
            status: "error",
            message: error.message
        });
    }
});

app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
