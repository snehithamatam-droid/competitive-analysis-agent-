CREATE TABLE public.businesses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    business_name TEXT NOT NULL,
    domain TEXT NOT NULL,
    location TEXT NOT NULL,
    goal TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE public.competitors (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    business_id UUID REFERENCES public.businesses(id) ON DELETE CASCADE,
    competitor_name TEXT NOT NULL,
    domain TEXT,
    location TEXT,
    website TEXT,
    description TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE public.analyses (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    business_id UUID REFERENCES public.businesses(id) ON DELETE CASCADE,
    status TEXT DEFAULT 'pending',
    analysis_result JSONB,
    recommendations JSONB,
    created_at TIMESTAMPTZ DEFAULT NOW()
);