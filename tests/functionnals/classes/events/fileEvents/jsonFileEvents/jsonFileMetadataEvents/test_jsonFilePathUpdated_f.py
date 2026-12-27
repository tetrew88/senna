"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFilePathUpdated
    target = JsonFileTarget()
