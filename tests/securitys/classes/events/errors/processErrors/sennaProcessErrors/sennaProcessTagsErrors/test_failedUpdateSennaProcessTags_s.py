"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedUpdateSennaProcessTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateSennaProcessTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateSennaProcessTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateSennaProcessTags
    target = SennaProcessTarget()
