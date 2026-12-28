"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessMetadataErrors.failedUpdateSennaProcessIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaProcessIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaProcessIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaProcessIdentity
    target = SennaProcessTarget()
