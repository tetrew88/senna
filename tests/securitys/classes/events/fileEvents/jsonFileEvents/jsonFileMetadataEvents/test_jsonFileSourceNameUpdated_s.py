"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileSourceNameUpdated
    target = JsonFileTarget()
