"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedInitializeExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInitializeExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInitializeExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInitializeExternalHost
    target = ExternalHostTarget()
