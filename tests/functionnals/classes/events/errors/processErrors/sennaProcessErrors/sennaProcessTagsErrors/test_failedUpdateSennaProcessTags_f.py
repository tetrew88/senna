"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessTagsErrors.failedUpdateSennaProcessTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateSennaProcessTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateSennaProcessTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateSennaProcessTags
    target = SennaProcessTarget()
