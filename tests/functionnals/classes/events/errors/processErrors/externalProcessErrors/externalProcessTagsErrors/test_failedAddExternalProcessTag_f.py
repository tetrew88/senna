"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedAddExternalProcessTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddExternalProcessTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddExternalProcessTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddExternalProcessTag
    target = ExternalProcessTarget()
