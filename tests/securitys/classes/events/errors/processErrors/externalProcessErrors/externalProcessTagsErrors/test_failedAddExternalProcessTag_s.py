"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedAddExternalProcessTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddExternalProcessTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddExternalProcessTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddExternalProcessTag
    target = ExternalProcessTarget()
