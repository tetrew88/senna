"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedRemoveSennaProcessTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveSennaProcessTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveSennaProcessTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveSennaProcessTag
    target = SennaProcessTarget()
