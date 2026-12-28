"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessTagsErrors.failedUpdateExternalProcessTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalProcessTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalProcessTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalProcessTags
    target = ExternalProcessTarget()
