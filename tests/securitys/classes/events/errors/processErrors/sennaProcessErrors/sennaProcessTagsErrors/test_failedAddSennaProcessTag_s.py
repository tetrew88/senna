"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedAddSennaProcessTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddSennaProcessTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddSennaProcessTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddSennaProcessTag
    target = SennaProcessTarget()
