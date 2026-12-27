"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessSourceName
    target = ProcessTarget()
