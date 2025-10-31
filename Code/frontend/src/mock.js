// Mock data for Vaquita awareness website

export const vaquitaFacts = {
  basicInfo: {
    scientificName: "Phocoena sinus",
    commonName: "Vaquita",
    discovered: 1958,
    currentPopulation: "< 10",
    habitat: "Northern Gulf of California, Mexico",
    size: "1.2-1.5 meters (4-5 feet)",
    weight: "30-55 kg (66-121 pounds)",
    lifespan: "20-25 years",
    status: "Critically Endangered"
  },
  
  threats: [
    {
      id: 1,
      title: "Gillnet Fishing",
      severity: "Critical",
      description: "Illegal gillnets used to catch totoaba accidentally trap vaquitas, leading to drowning.",
      impact: "Primary cause of population decline",
      icon: "net"
    },
    {
      id: 2,
      title: "Totoaba Trade",
      severity: "High",
      description: "High demand for totoaba swim bladders in Asia drives illegal fishing in vaquita habitat.",
      impact: "Creates economic incentive for dangerous fishing methods",
      icon: "fish"
    },
    {
      id: 3,
      title: "Habitat Loss",
      severity: "Medium",
      description: "Pollution and human activities degrade the marine environment.",
      impact: "Reduces available safe habitat",
      icon: "home"
    },
    {
      id: 4,
      title: "Climate Change",
      severity: "Medium",
      description: "Rising sea temperatures and changing ocean conditions affect food sources.",
      impact: "Long-term habitat viability",
      icon: "thermometer"
    }
  ],

  conservationActions: [
    {
      id: 1,
      title: "Share on Social Media",
      description: "Spread awareness about the vaquita crisis to your network",
      difficulty: "Easy",
      impact: "High",
      timeRequired: "5 minutes",
      platforms: ["Twitter", "Instagram", "Facebook", "TikTok"]
    },
    {
      id: 2,
      title: "Sign Petitions",
      description: "Support international pressure for stronger protection measures",
      difficulty: "Easy",
      impact: "Medium",
      timeRequired: "2 minutes",
      organizations: ["Change.org", "Sea Shepherd", "WWF"]
    },
    {
      id: 3,
      title: "Donate to Conservation",
      description: "Support organizations working to protect vaquitas and their habitat",
      difficulty: "Easy",
      impact: "High",
      timeRequired: "5 minutes",
      organizations: ["Sea Shepherd", "Vaquita CPR", "NRDC", "WWF Mexico"]
    },
    {
      id: 4,
      title: "Contact Representatives",
      description: "Urge government officials to support marine conservation efforts",
      difficulty: "Medium",
      impact: "High",
      timeRequired: "15 minutes",
      tips: ["Find your representatives online", "Use provided email templates", "Make phone calls"]
    }
  ],

  organizations: [
    {
      id: 1,
      name: "Sea Shepherd Conservation Society",
      website: "https://seashepherd.org",
      description: "Direct action marine conservation organization protecting vaquitas through patrol operations",
      donationLink: "https://seashepherd.org/donate",
      logo: "/images/sea-shepherd-logo.png"
    },
    {
      id: 2,
      name: "Vaquita CPR",
      website: "https://vaquitacpr.org",
      description: "International conservation effort focused specifically on vaquita protection",
      donationLink: "https://vaquitacpr.org/donate",
      logo: "/images/vaquita-cpr-logo.png"
    },
    {
      id: 3,
      name: "World Wildlife Fund (WWF)",
      website: "https://www.worldwildlife.org",
      description: "Global conservation organization working on marine habitat protection",
      donationLink: "https://support.worldwildlife.org/donate",
      logo: "/images/wwf-logo.png"
    },
    {
      id: 4,
      name: "Natural Resources Defense Council (NRDC)",
      website: "https://www.nrdc.org",
      description: "Environmental advocacy group pushing for policy changes to protect marine life",
      donationLink: "https://www.nrdc.org/donate",
      logo: "/images/nrdc-logo.png"
    }
  ],

  petitions: [
    {
      id: 1,
      title: "Ban All Gillnets in Vaquita Habitat",
      platform: "Change.org",
      signatures: "156,432",
      target: "Mexican Government & President López Obrador",
      description: "Demand permanent ban on all gillnet fishing in the Gulf of California",
      url: "https://change.org/ban-gillnets-vaquita",
      urgent: true
    },
    {
      id: 2,
      title: "Strengthen International Enforcement",
      platform: "Avaaz",
      signatures: "89,234",
      target: "United Nations & International Maritime Organization",
      description: "Increase international pressure and enforcement assistance",
      url: "https://avaaz.org/vaquita-enforcement",
      urgent: false
    },
    {
      id: 3,
      title: "Support Alternative Livelihoods Program",
      platform: "Care2",
      signatures: "67,891",
      target: "Mexican Fisheries Department",
      description: "Fund alternative fishing methods and economic opportunities for local fishermen",
      url: "https://care2.com/vaquita-alternatives",
      urgent: false
    }
  ],

  timeline: [
    { year: 1958, event: "Vaquita first discovered and scientifically described" },
    { year: 1993, event: "First population estimate: ~567 individuals" },
    { year: 2008, event: "Population drops to ~245 individuals" },
    { year: 2014, event: "Population estimated at ~97 individuals" },
    { year: 2016, event: "Emergency protection measures implemented" },
    { year: 2018, event: "Population falls below 30 individuals" },
    { year: 2021, event: "Population estimated at 10-30 individuals" },
    { year: 2024, event: "Current estimate: fewer than 10 individuals remain" }
  ],

  resources: [
    {
      id: 1,
      title: "Vaquita Fact Sheet (PDF)",
      type: "document",
      description: "Comprehensive fact sheet about vaquita biology and conservation status",
      downloadUrl: "/downloads/vaquita-fact-sheet.pdf",
      size: "2.3 MB"
    },
    {
      id: 2,
      title: "Educational Presentation Kit",
      type: "presentation",
      description: "PowerPoint presentation for schools and community groups",
      downloadUrl: "/downloads/vaquita-presentation.pptx",
      size: "15.7 MB"
    },
    {
      id: 3,
      title: "Social Media Graphics Pack",
      type: "graphics",
      description: "Ready-to-share graphics for social media awareness campaigns",
      downloadUrl: "/downloads/vaquita-social-graphics.zip",
      size: "8.9 MB"
    },
    {
      id: 4,
      title: "Vaquita Documentary (Stream)",
      type: "video",
      description: "Award-winning documentary about the vaquita conservation crisis",
      streamUrl: "https://vimeo.com/vaquita-documentary",
      duration: "52 minutes"
    }
  ]
};