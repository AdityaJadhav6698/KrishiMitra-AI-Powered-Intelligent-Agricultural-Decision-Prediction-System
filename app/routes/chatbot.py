from flask import Blueprint, render_template, request, jsonify
from app.routes.auth import login_required

chatbot_bp = Blueprint('chatbot', __name__)

@chatbot_bp.route('/chat')
@login_required
def index():
    return render_template('chat.html')

@chatbot_bp.route('/chatbot', methods=['POST'])
def chatbot_api():
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({'response': 'Please enter a query.'}), 400
        
    message = data['message'].lower().strip()
    language = data.get('language', 'en')
    
    # Simple semantic keyword matching for agriculture
    if 'crop' in message or 'grow' in message or 'recommend' in message:
        if language == 'hi':
            response = "फसल सलाह: तापमान, वर्षा और मिट्टी की जांच (NPK स्तर) के अनुसार उपयुक्त फसल चुनें। आप हमारे 'फसल अनुशंसा' टैब का उपयोग कर सकते हैं।"
        else:
            response = "Crop Advice: Crop selection depends heavily on your soil NPK levels, temperature, and water availability. Use our Crop Recommendation tab in KrishiMitra to predict the perfect crop for your farm."
            
    elif 'yellow' in message or 'leaf' in message or 'leaves' in message or 'disease' in message:
        if language == 'hi':
            response = "पीली पत्तियां आम तौर पर नाइट्रोजन की कमी या फंगल संक्रमण के कारण होती हैं। कृपया निदान के लिए हमारे 'रोग संसूचक' टैब पर पत्ती की फोटो अपलोड करें।"
        else:
            response = "Yellowing leaves typically indicate a Nitrogen deficiency or a fungal leaf spot. Take a photo of the leaf and upload it in the 'Disease Scanner' tab for an instant computer vision diagnosis."
            
    elif 'fertilizer' in message or 'npk' in message or 'urea' in message:
        if language == 'hi':
            response = "उर्वरक सलाह: नाइट्रोजन के लिए यूरिया, फास्फोरस के लिए DAP/SSP और पोटैशियम के लिए MOP का उपयोग करें। सही मात्रा जानने के लिए उर्वरक कैलकुलेटर का उपयोग करें।"
        else:
            response = "Fertilizer Schedule: Standard recommendation is Urea for Nitrogen, DAP/SSP for Phosphorus, and MOP for Potassium. Try inputting your soil NPK levels in our 'Fertilizer Advisor' tab for a customized application plan."
            
    elif 'irrigate' in message or 'water' in message or 'rain' in message:
        if language == 'hi':
            response = "सिंचाई अनुकूलन: मिट्टी की नमी का स्तर 40-50% से नीचे जाने पर सिंचाई करें। टमाटर को प्रति दिन लगभग 1-1.5 इंच पानी की आवश्यकता होती है।"
        else:
            response = "Irrigation System: Keep soil moisture levels above 40-50%. Most crops benefit from drip irrigation to conserve water by up to 35-40% compared to flood irrigation."
            
    elif 'price' in message or 'market' in message or 'sell' in message:
        if language == 'hi':
            response = "बाजार मूल्य: कीमतें उतार-चढ़ाव वाली हो सकती हैं। हमारी भविष्य की मूल्य प्रवृत्तियों और सर्वोत्तम विक्रय तिथि को देखने के लिए 'मूल्य पूर्वानुमान' केंद्र की जांच करें।"
        else:
            response = "Market Prediction: Prices change based on seasonal harvest and demands. Check our 'Market Price Predictor' tab to forecast prices for the next 15 days and get the optimal hold/sell decision."
            
    else:
        if language == 'hi':
            response = "नमस्ते! मैं आपका कृषि एआई सहायक हूं। आप मुझसे फसल चुनाव, रोग नियंत्रण, उर्वरक और सिंचाई के बारे में प्रश्न पूछ सकते हैं।"
        else:
            response = "Hello! I am your Krishi AI Assistant. Feel free to ask me anything about crop recommendations, leaf diseases, fertilizers, watering schedules, or market rates."
            
    return jsonify({
        'response': response
    })
