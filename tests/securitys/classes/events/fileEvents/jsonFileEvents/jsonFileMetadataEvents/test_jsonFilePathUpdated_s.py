"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFilePathUpdated
    target = JsonFileTarget()
