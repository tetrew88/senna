"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileDescriptionUpdated
    target = JsonFileTarget()
