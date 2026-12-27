"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileDescriptionUpdated
    target = JsonFileTarget()
