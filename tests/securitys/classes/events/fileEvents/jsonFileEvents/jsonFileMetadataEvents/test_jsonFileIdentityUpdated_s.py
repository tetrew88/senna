"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileIdentityUpdated
    target = JsonFileTarget()
