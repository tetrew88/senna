"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessDescription
    target = ProcessTarget()
