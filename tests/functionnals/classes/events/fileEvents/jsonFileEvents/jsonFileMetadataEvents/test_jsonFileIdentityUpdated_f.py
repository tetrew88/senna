"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileIdentityUpdated
    target = JsonFileTarget()
