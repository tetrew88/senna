"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.fileErrors.jsonFileErrors.jsonFileMetadataErrors.failedUpdateJsonFileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateJsonFileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateJsonFileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateJsonFileIdentity
    target = JsonFileTarget()
