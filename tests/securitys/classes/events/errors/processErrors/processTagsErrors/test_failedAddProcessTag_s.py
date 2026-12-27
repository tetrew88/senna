"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedAddProcessTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddProcessTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddProcessTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddProcessTag
    target = ProcessTarget()
