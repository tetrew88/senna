"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.hostTagsErrors.failedAddHostTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddHostTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddHostTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddHostTag
    target = HostTarget()
