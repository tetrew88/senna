"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.operatingSystemErrors.operatingSystemTagsErrors.failedRemoveOperatingSystemTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveOperatingSystemTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveOperatingSystemTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveOperatingSystemTag
    target = OperatingSystemTarget()
