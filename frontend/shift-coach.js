// SHIFT COACH CONFIG
export const SHIFT_COACH_CONFIG = {
    intro: {
      title: "Rotational Shift Nutrition Coach",
      subtitle: "Evidence-based suggestions for day, evening, night and rotating shifts.",
      keyPrinciples: [
        "Aim for 3 balanced meals and 2–3 light snacks in each 24-hour period",
        "Eat your main meal 2–3 hours BEFORE the shift starts",
        "Plan and carry meals from home",
        "Keep caffeine away from the last 4–6 hours before sleep",
        "Stay hydrated with water or unsweetened drinks",
      ],
    },
  
    shiftTypes: {
      day: {
        id: "day",
        label: "Day Shift (06:00–18:00)",
        description: "Focus on strong breakfast and consistent meal timing",
        schedule: [
          { time: "06:00", name: "Breakfast", tips: "Balanced carbs + protein + fats" },
          { time: "09:00", name: "Mid-morning snack", tips: "Light snack before lunch" },
          { time: "12:30", name: "Lunch", tips: "Main meal, keep you full" },
          { time: "16:00", name: "Evening snack", tips: "Avoid heavy fried items" },
          { time: "19:30", name: "Dinner", tips: "Lighter than lunch" },
        ],
        meals: {
          breakfast: ["2–3 idlis with sambar + 1 egg", "Masala oats with vegetables"],
          lunch: ["2 rotis + dal + sabzi + salad", "Brown rice + rajma"],
          dinner: ["2 phulkas + paneer bhurji + salad", "Grilled chicken + veggies"],
        }
      },
  
      evening: {
        id: "evening",
        label: "Evening Shift (14:00–23:00)",
        description: "Main meal before shift, light snacks during",
        schedule: [
          { time: "09:00", name: "Brunch", tips: "Mix of carbs and protein" },
          { time: "13:00", name: "Pre-shift meal", tips: "Heavier meal" },
          { time: "17:00", name: "Mid-shift snack", tips: "Light snack" },
          { time: "21:00", name: "Late snack", tips: "Very light" },
        ],
        meals: {
          brunch: ["Poha/upma with peanuts", "Besan chilla with veg"],
          preShift: ["2–3 rotis + dal + leafy veg", "Rice + sambar"],
          lateSnack: ["Tomato soup + paneer", "1–2 phulkas + sabzi"],
        }
      },
  
      night: {
        id: "night",
        label: "Night Shift (18:00–06:00)",
        description: "Main meal before shift, light snacks during night",
        keyPoints: [
          "Main dinner 1–2 hours BEFORE shift",
          "Light snacks + fluids during night (00:00–04:00)",
          "Avoid large fatty meals after midnight",
        ],
        schedule: [
          { time: "17:00", name: "Pre-shift meal", tips: "Heaviest meal" },
          { time: "20:30", name: "Snack 1", tips: "Carb + protein" },
          { time: "23:30", name: "Light night lunch", tips: "Small portion" },
          { time: "03:00", name: "Snack 2", tips: "Very light" },
          { time: "06:30", name: "Pre-sleep snack", tips: "Protein-based" },
        ],
        meals: {
          preShift: ["2 rotis + dal + sabzi + salad", "Brown rice + chicken curry"],
          lightSnack: ["Fruit + nuts", "Greek curd + seeds"],
          nightLunch: ["Vegetable pulao + raita", "1–2 phulkas + dry sabzi"],
        }
      },
  
      rotating: {
        id: "rotating",
        label: "Rotational Shifts (changing every few days)",
        description: "Keep consistent structure, shift timing based on current shift",
        strategy: [
          "Keep total calories similar; only shift timing",
          "Shift meals 2–3 hours per day when changing shifts",
          "Keep one anchor meal with family at similar time",
        ],
        patterns: {
          dayShift: ["06:30 Breakfast", "10:00 Snack", "13:00 Lunch", "17:00 Snack", "20:00 Dinner"],
          nightShift: ["12:00 Brunch", "16:00 Snack", "18:00 Main meal", "22:00 Light meal", "03:00 Snack"],
        }
      },
    },
  
    tips: {
      do: [
        "Carry water bottle – aim for 2–2.5 L/day",
        "Pack meals in advance on off-days",
        "Include 2–3 servings of vegetables and 2 fruits daily",
      ],
      dont: [
        "Avoid large meals in the middle of night",
        "Avoid energy drinks and sugary beverages",
        "Don't rely only on biscuits, chips, namkeen",
      ],
    },
  };
  
  // Function to get recommendations
  export function getShiftRecommendations(shiftType) {
    return SHIFT_COACH_CONFIG.shiftTypes[shiftType] || null;
  }
  