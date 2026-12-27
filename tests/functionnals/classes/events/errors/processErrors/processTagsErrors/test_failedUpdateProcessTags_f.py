"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processTagsErrors.failedUpdateProcessTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateProcessTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateProcessTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateProcessTags
    target = ProcessTarget()
