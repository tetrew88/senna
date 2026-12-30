"""
    applications with a window used by the tests: nothing appears on the screen
"""

"""extra import"""
import shutil

"""core imports"""
from tests.commons.testHelpers.testApplications import ApplicationTests
from tests.commons.testHelpers.testGraphics import *
from tests.commons.testHelpers.testMods import ModTests
from globalValues import *
from classes.applications.graphicApplication import GraphicApplication
from classes.graphics.elements.graphicElement import GraphicElement
from classes.mods.mod import Mod

EXAMPLES_DIRECTORY = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))), "examples")

GRAPHIC_CODE = """
from classes.applications.graphicApplication import GraphicApplication

class TestedApplication(GraphicApplication):
    def create_content(self, window):
        window.add_element(self.get_element_class("Label")(elementName="label", displayText="hello", readOnly=False))
"""

class GraphicApplicationTests(GraphicTests):
    """
        mother of the tests of the applications with a window: each test has its own applications, mods and theme of the user
    """
    def setUp(self):
        GraphicTests.setUp(self)
        temporaryDirectory = self.directory
        # the folders and the authorizations of the tests of the applications and of the mods
        ApplicationTests.setUp(self)
        applicationsDirectory = self.applicationsDirectory
        ModTests.setUp(self)
        self.applicationsDirectory = applicationsDirectory
        shutil.rmtree(temporaryDirectory, ignore_errors=True)

        self.themePath = os.path.join(self.directory, "graphicTheme.json")
        originalMethod = GraphicApplication.get_user_theme_path
        GraphicApplication.get_user_theme_path = lambda application: self.themePath
        self.addCleanup(setattr, GraphicApplication, "get_user_theme_path", originalMethod)

    def tearDown(self):
        GraphicTests.tearDown(self)
        GraphicElement.graphicTheme = None
        GraphicElement.classRegistry = None
        GraphicElement.displayScale = 1.0

    # methods of the tests of the applications and of the mods, the names of ModTests are different
    create_folder = ApplicationTests.create_folder
    write_file = ApplicationTests.write_file
    create_application = ApplicationTests.create_application
    kill_application = ApplicationTests.kill_application
    read_log = ApplicationTests.read_log
    wait_until = ApplicationTests.wait_until
    forget_mods = ModTests.forget_mods

    def create_graphic_application(self, applicationClass=GraphicApplication, name: str = "weather"):
        """
            method used for create an application which works in the program of the test

                return:
                    GraphicApplication
        """
        return applicationClass.__init_from_directory__(self.create_folder(name, GRAPHIC_CODE), readOnly=False)

    def install_mod(self, application, isAuthorized: bool = True):
        """
            method used for copy the mod of the folder "examples" in an application

                return:
                    None
        """
        directory = application.get_data_path(os.path.join(GRAPHIC_MODS_FOLDER_NAME, "spaceship"))
        shutil.copytree(os.path.join(EXAMPLES_DIRECTORY, "mods", "spaceship"), directory, ignore=shutil.ignore_patterns("__pycache__"))

        if isAuthorized:
            assert Mod.__init_from_directory__(directory, readOnly=False).authorize() == True
