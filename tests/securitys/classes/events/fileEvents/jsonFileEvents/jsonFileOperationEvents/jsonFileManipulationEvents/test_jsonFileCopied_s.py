"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileOperationEvents.jsonFileManipulationEvents.jsonFileCopied import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileCopied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileCopied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileCopied
    target = JsonFileTarget()
