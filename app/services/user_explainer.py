# def get_user_explanation(input_type: str, risk: str):
#     explanations = {
#         "SMS": {
#             "LOW": {
#                 "title": "🟢 Safe Message",
#                 "why": [
#                     "No scam patterns detected",
#                     "No suspicious links found"
#                 ],
#                 "action": [
#                     "You can safely ignore or read this message"
#                 ]
#             },
#             "MEDIUM": {
#                 "title": "⚠️ Suspicious Message",
#                 "why": [
#                     "Contains promotional or misleading language",
#                     "Link source is unclear"
#                 ],
#                 "action": [
#                     "Avoid clicking links",
#                     "Verify with the official source"
#                 ]
#             },
#             "HIGH": {
#                 "title": "🚨 High Risk Message",
#                 "why": [
#                     "Claims a free reward",
#                     "Creates urgency",
#                     "Contains an external link"
#                 ],
#                 "action": [
#                     "Do not click the link",
#                     "Do not reply",
#                     "Delete the message"
#                 ]
#             }
#         },

#         "LINK": {
#             "LOW": {
#                 "title": "🟢 Safe Link",
#                 "why": [
#                     "Domain is well-known",
#                     "No phishing patterns found"
#                 ],
#                 "action": [
#                     "You may proceed carefully"
#                 ]
#             },
#             "MEDIUM": {
#                 "title": "⚠️ Suspicious Link",
#                 "why": [
#                     "Shortened or masked URL",
#                     "Domain age is low"
#                 ],
#                 "action": [
#                     "Avoid entering personal information",
#                     "Verify the website manually"
#                 ]
#             },
#             "HIGH": {
#                 "title": "🚨 High Risk Link",
#                 "why": [
#                     "Looks like a phishing website",
#                     "Attempts to steal credentials"
#                 ],
#                 "action": [
#                     "Do not open the link",
#                     "Close the browser immediately"
#                 ]
#             }
#         },

#         "UPI": {
#             "LOW": {
#                 "title": "🟢 Safe UPI ID",
#                 "why": [
#                     "Issued by a trusted bank",
#                     "Follows valid UPI format"
#                 ],
#                 "action": [
#                     "Safe to proceed with payment"
#                 ]
#             },
#             "MEDIUM": {
#                 "title": "⚠️ Suspicious UPI ID",
#                 "why": [
#                     "Unknown or uncommon handle",
#                     "UPI format looks unusual"
#                 ],
#                 "action": [
#                     "Verify recipient name carefully",
#                     "Avoid large payments"
#                 ]
#             },
#             "HIGH": {
#                 "title": "🚨 High Risk UPI ID",
#                 "why": [
#                     "Unknown UPI handle",
#                     "Frequently used in scam reports"
#                 ],
#                 "action": [
#                     "Do not send money",
#                     "Report the UPI ID"
#                 ]
#             }
#         }
#     }


#     return explanations.get(input_type, {}).get(risk)


# def get_user_explanation(input_type: str, risk: str):
#     explanations = {
#         "SMS": {
#             "LOW": {
#                 "title": "🟢 Safe Message",
#                 "why": [
#                     "No scam patterns detected",
#                     "No suspicious links found"
#                 ],
#                 "what_should_you_do": [
#                     "You can safely ignore or read this message"
#                 ]
#             },
#             "MEDIUM": {
#                 "title": "⚠️ Suspicious Message",
#                 "why": [
#                     "Contains promotional or misleading language",
#                     "Link source is unclear"
#                 ],
#                 "what_should_you_do": [
#                     "Avoid clicking links",
#                     "Verify with the official source"
#                 ]
#             },
#             "HIGH": {
#                 "title": "🚨 High Risk Message",
#                 "why": [
#                     "Claims a free reward",
#                     "Creates urgency",
#                     "Contains an external link"
#                 ],
#                 "what_should_you_do": [
#                     "Do not click the link",
#                     "Do not reply",
#                     "Delete the message"
#                 ]
#             }
#         },

#         "LINK": {
#             "LOW": {
#                 "title": "🟢 Safe Link",
#                 "why": [
#                     "Domain is well-known",
#                     "No phishing patterns found"
#                 ],
#                 "what_should_you_do": [
#                     "You may proceed carefully"
#                 ]
#             },
#             "MEDIUM": {
#                 "title": "⚠️ Suspicious Link",
#                 "why": [
#                     "Shortened or masked URL",
#                     "Domain age is low"
#                 ],
#                 "what_should_you_do": [
#                     "Avoid entering personal information",
#                     "Verify the website manually"
#                 ]
#             },
#             "HIGH": {
#                 "title": "🚨 High Risk Link",
#                 "why": [
#                     "Looks like a phishing website",
#                     "Attempts to steal credentials"
#                 ],
#                 "what_should_you_do": [
#                     "Do not open the link",
#                     "Close the browser immediately"
#                 ]
#             }
#         },

#         "UPI": {
#             "LOW": {
#                 "title": "🟢 Safe UPI ID",
#                 "why": [
#                     "Issued by a trusted bank",
#                     "Follows valid UPI format"
#                 ],
#                 "what_should_you_do": [
#                     "Safe to proceed with payment"
#                 ]
#             },
#             "MEDIUM": {
#                 "title": "⚠️ Suspicious UPI ID",
#                 "why": [
#                     "Unknown or uncommon handle",
#                     "UPI format looks unusual"
#                 ],
#                 "what_should_you_do": [
#                     "Verify recipient name carefully",
#                     "Avoid large payments"
#                 ]
#             },
#             "HIGH": {
#                 "title": "🚨 High Risk UPI ID",
#                 "why": [
#                     "Unknown UPI handle",
#                     "Frequently used in scam reports"
#                 ],
#                 "what_should_you_do": [
#                     "Do not send money",
#                     "Report the UPI ID"
#                 ]
#             }
#         }
#     }

#     # Return a default explanation if input_type or risk is invalid
#     return explanations.get(input_type, {}).get(risk, {
#         "title": "⚠️ Unknown",
#         "why": ["No explanation available"],
#         "what_should_you_do": ["Proceed with caution"]
#     })
def get_user_explanation(input_type: str, risk: str):
    explanations = {
        "SMS": {
            "LOW": {
                "title": "🟢 Safe Message",
                "why": [
                    "No scam patterns detected",
                    "No suspicious links found"
                ],
                "what_should_you_do": [
                    "You can safely ignore or read this message"
                ]
            },
            "MEDIUM": {
                "title": "⚠️ Suspicious Message",
                "why": [
                    "Contains promotional or misleading language",
                    "Link source is unclear"
                ],
                "what_should_you_do": [
                    "Avoid clicking links",
                    "Verify with the official source"
                ]
            },
            "HIGH": {
                "title": "🚨 High Risk Message",
                "why": [
                    "Claims a free reward",
                    "Creates urgency",
                    "Contains an external link"
                ],
                "what_should_you_do": [
                    "Do not click the link",
                    "Do not reply",
                    "Delete the message"
                ]
            }
        },

        "LINK": {
            "LOW": {
                "title": "🟢 Safe Link",
                "why": [
                    "Domain is well-known",
                    "No phishing patterns found"
                ],
                "what_should_you_do": [
                    "You may proceed carefully"
                ]
            },
            "MEDIUM": {
                "title": "⚠️ Suspicious Link",
                "why": [
                    "Shortened or masked URL",
                    "Domain age is low"
                ],
                "what_should_you_do": [
                    "Avoid entering personal information",
                    "Verify the website manually"
                ]
            },
            "HIGH": {
                "title": "🚨 High Risk Link",
                "why": [
                    "Looks like a phishing website",
                    "Attempts to steal credentials"
                ],
                "what_should_you_do": [
                    "Do not open the link",
                    "Close the browser immediately"
                ]
            }
        },

        "UPI": {
            "LOW": {
                "title": "🟢 Safe UPI ID",
                "why": [
                    "Issued by a trusted bank",
                    "Follows valid UPI format"
                ],
                "what_should_you_do": [
                    "Safe to proceed with payment"
                ]
            },
            "MEDIUM": {
                "title": "⚠️ Suspicious UPI ID",
                "why": [
                    "Unknown or uncommon handle",
                    "UPI format looks unusual"
                ],
                "what_should_you_do": [
                    "Verify recipient name carefully",
                    "Avoid large payments"
                ]
            },
            "HIGH": {
                "title": "🚨 High Risk UPI ID",
                "why": [
                    "Unknown UPI handle",
                    "Frequently used in scam reports"
                ],
                "what_should_you_do": [
                    "Do not send money",
                    "Report the UPI ID"
                ]
            }
        },

        # ✅ NEW QR section
        "QR": {
            "LOW": {
                "title": "🟢 Safe QR",
                "why": [
                    "UPI QR is standard or from trusted source",
                    "No suspicious links or scam indicators"
                ],
                "what_should_you_do": [
                    "You can safely scan and proceed"
                ]
            },
            "MEDIUM": {
                "title": "⚠️ Suspicious QR",
                "why": [
                    "UPI QR is unusual or unverified",
                    "May contain unclear links"
                ],
                "what_should_you_do": [
                    "Verify recipient before scanning",
                    "Do not share personal info"
                ]
            },
            "HIGH": {
                "title": "🚨 High Risk QR",
                "why": [
                    "UPI QR contains scam keywords or external links",
                    "Frequently used in fraud reports"
                ],
                "what_should_you_do": [
                    "Do not scan",
                    "Report the QR code",
                    "Delete or ignore it"
                ]
            }
        }
    }

    # Return a default explanation if input_type or risk is invalid
    return explanations.get(input_type, {}).get(risk, {
        "title": "⚠️ Unknown",
        "why": ["No explanation available"],
        "what_should_you_do": ["Proceed with caution"]
    })