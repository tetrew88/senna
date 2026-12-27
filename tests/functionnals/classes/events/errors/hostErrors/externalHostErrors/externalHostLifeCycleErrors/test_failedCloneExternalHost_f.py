"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedCloneExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCloneExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCloneExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCloneExternalHost
    target = ExternalHostTarget()
