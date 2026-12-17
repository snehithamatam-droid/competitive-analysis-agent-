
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
app.listen(PORT, () => {
    console.log(`Server running on port ${PORT}`);
});
