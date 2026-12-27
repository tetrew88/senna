"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileExtraDataUpdated
    target = JsonFileTarget()
