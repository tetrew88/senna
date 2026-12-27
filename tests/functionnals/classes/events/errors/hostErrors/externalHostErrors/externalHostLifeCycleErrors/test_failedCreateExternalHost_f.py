"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedCreateExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCreateExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCreateExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCreateExternalHost
    target = ExternalHostTarget()
