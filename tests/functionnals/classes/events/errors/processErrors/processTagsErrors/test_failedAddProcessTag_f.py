"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedAddProcessTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddProcessTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddProcessTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddProcessTag
    target = ProcessTarget()
