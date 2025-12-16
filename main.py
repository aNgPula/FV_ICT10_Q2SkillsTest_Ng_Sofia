from pyscript import document, display

def club_info(e):
    ChoosenClub = document.getElementById("Club").value #For the python to know what option the user selected by the getElementById.value method
    
    ScienceClub = {
        'Name': 'Science Club',
        'Description': "A club for curious scientists",
        'Meeting': 'Tuesday  03:00 - 04:00 PM',
        'Venue': 'Room 404',
        'Mod': 'Ms. Jameelyn Maramag',
        'Members': '19'
        } #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    DanceClub = {
        'Name': 'Dance Club',
        'Description': 'A club for enthuastic performers',
        'Meeting': 'Tuesday 03:00 - 05:00 PM',
        'Venue': 'Teatro Preciosa',
        'Mod': 'Mr. Cases',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    MarchBand = {
        'Name': 'Marching Band',
        'Description': 'A band filled with talented instrumentalists',
        'Meeting': 'Tuesday and Wednesday 03:00-4:30 PM',
        'Venue': 'Band Room',
        'Mod': 'Mr. Emilio Alumno',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    GleeClub = {
        'Name': 'Glee Club',
        'Description': 'A club for serene singers',
        'Meeting': 'Monday 03:00-05:00 PM',
        'Venue': 'High School Music Room',
        'Mod': 'Mr. Denver Martin',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    MathClub = {
        'Name': 'Math Club',
        'Description': 'A club for intellegent mathimaticians',
        'Meeting': 'Monday 02:30-03:00 PM',
        'Venue': 'Room 404',
        'Mod': 'Mr. Nicole Gabuya',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    CommArtsClub = {
        'Name': 'Communications Arts Club',
        'Description': 'A club for creative writers',
        'Meeting': 'Wednesday 03:00 - 04:00 PM, Friday 03:00 - 04:00 PM',
        'Venue': 'Room 406',
        'Mod': ' Ms. Yannis Fernandez',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    COCC = {
        'Name': 'Cadet Officer Candidate Course',
        'Description': 'A course for disciplined cadets',
        'Meeting': 'Wednesday 02:30-04:30 PM',
        'Venue': 'Quadrangle/Teatro Preciosa',
        'Mod': 'SSgt. Jemima David',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    SocSciClub = {
        'Name': 'Social Science Club',
        'Description': 'A club for history lovers',
        'Meeting': 'Tuesday 03:00 - 4:00 PM',
        'Venue': 'Room 409',
        'Mod': 'Mr. Roberto Lim',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    VBallVarsity = {
        'Name': 'Volleyball Varsity',
        'Description': 'A varsity for energetic volleyball players',
        'Meeting': 'Wednesday 03:00 - 04:00 PM',
        'Venue': 'Quadrangle',
        'Mod': 'Mr. Adrian Ruiz',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    BBallVarsity = {
        'Name': 'Basketball Varsity',
        'Description': 'A varsity for active basketball players',
        'Meeting': 'Monday 03:00 - 04:00 PM',
        'Venue': 'Quadrangle',
        'Mod': 'Mr. Adrian Ruiz',
        'Members': '19'
    }  #For the f string since I will then just call the key of the pairing in the dictionary for the information needed in specific parts.

    if ChoosenClub == 'SciClub':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{ScienceClub['Name']}\nDescription: {ScienceClub['Description']}\nMeeting Time: {ScienceClub['Meeting']}\nLocation: {ScienceClub['Venue']}\nModerator: {ScienceClub['Mod']}\nMembers: {ScienceClub['Members']} </pre>"""
        #If the person chooses the Science Club option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file. 

    elif ChoosenClub == 'DanceClub':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{DanceClub['Name']}\nDescription: {DanceClub['Description']}\nMeeting Time: {DanceClub['Meeting']}\nLocation: {DanceClub['Venue']}\nModerator: {DanceClub['Mod']}\nMembers: {DanceClub['Members']} </pre>"""
        #If the person chooses the Dance Club option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.

    elif ChoosenClub == 'MarchBand':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{MarchBand['Name']}\nDescription: {MarchBand['Description']}\nMeeting Time: {MarchBand['Meeting']}\nLocation: {MarchBand['Venue']}\nModerator: {MarchBand['Mod']}\nMembers: {MarchBand['Members']} </pre>"""
        #If the person chooses the Marching Band Club option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.

    elif ChoosenClub == 'GleeClub':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{GleeClub['Name']}\nDescription: {GleeClub['Description']}\nMeeting Time: {GleeClub['Meeting']}\nLocation: {GleeClub['Venue']}\nModerator: {GleeClub['Mod']}\nMembers: {GleeClub['Members']} </pre>"""
        #If the person chooses the Glee Club option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.

    elif ChoosenClub == 'MathClub':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{MathClub['Name']}\nDescription: {MathClub['Description']}\nMeeting Time: {MathClub['Meeting']}\nLocation: {MathClub['Venue']}\nModerator: {MathClub['Mod']}\nMembers: {MathClub['Members']} </pre>"""
        #If the person chooses the Math Club option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.

    elif ChoosenClub == 'CommArtsClub':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{CommArtsClub['Name']}\nDescription: {CommArtsClub['Description']}\nMeeting Time: {CommArtsClub['Meeting']}\nLocation: {CommArtsClub['Venue']}\nModerator: {CommArtsClub['Mod']}\nMembers: {CommArtsClub['Members']} </pre>"""
        #If the person chooses the Communication Arts Club option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.

    elif ChoosenClub == 'COCC':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{COCC['Name']}\nDescription: {COCC['Description']}\nMeeting Time: {COCC['Meeting']}\nLocation: {COCC['Venue']}\nModerator: {COCC['Mod']}\nMembers: {COCC['Members']} </pre>"""
        #If the person chooses the Cadet Officer Candidate Course Club option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.

    elif ChoosenClub == 'SocSciClub':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{SocSciClub['Name']}\nDescription: {SocSciClub['Description']}\nMeeting Time: {SocSciClub['Meeting']}\nLocation: {SocSciClub['Venue']}\nModerator: {SocSciClub['Mod']}\nMembers: {SocSciClub['Members']} </pre>"""
        #If the person chooses the Social Science Club option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.

    elif ChoosenClub == 'VBallVarsity':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{VBallVarsity['Name']}\nDescription: {VBallVarsity['Description']}\nMeeting Time: {VBallVarsity['Meeting']}\nLocation: {VBallVarsity['Venue']}\nModerator: {VBallVarsity['Mod']}\nMembers: {VBallVarsity['Members']} </pre>"""
        #If the person chooses the Vollleyball Varsity option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.

    elif ChoosenClub == 'BBallVarsity':
        document.getElementById("ClubInfo").innerHTML = f""" <pre>{BBallVarsity['Name']}\nDescription: {BBallVarsity['Description']}\nMeeting Time: {BBallVarsity['Meeting']}\nLocation: {BBallVarsity['Venue']}\nModerator: {BBallVarsity['Mod']}\nMembers: {BBallVarsity['Members']} </pre>"""
        #If the person chooses the Basketball Varsity option, then this message will generate using the dictionary key and value pairs to get the necessary information. I used the innerHTML method instead due to having issues with the escape characters. This is also the reason why I used the <pre> tag as it preserves the text and makes the line breaks translate into the HTML file.
