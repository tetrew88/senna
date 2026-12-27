"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedChangeExternalHostPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeExternalHostPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeExternalHostPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeExternalHostPriority
    target = ExternalHostTarget()
