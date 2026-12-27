"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostTagsErrors.failedUpdateExternalHostTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalHostTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalHostTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalHostTags
    target = ExternalHostTarget()
