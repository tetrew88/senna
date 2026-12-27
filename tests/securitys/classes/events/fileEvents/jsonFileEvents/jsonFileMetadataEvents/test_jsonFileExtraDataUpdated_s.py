"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileExtraDataUpdated
    target = JsonFileTarget()
