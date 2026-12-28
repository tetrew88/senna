"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedRemoveExternalProcessTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveExternalProcessTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveExternalProcessTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveExternalProcessTag
    target = ExternalProcessTarget()
