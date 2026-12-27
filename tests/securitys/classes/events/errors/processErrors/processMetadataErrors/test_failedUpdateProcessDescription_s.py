"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateProcessDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateProcessDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateProcessDescription
    target = ProcessTarget()
