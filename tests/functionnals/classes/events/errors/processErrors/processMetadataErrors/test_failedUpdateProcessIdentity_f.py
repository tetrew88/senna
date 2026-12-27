"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processMetadataErrors.failedUpdateProcessIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessIdentity
    target = ProcessTarget()
