"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedUpdateDomicileTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileTimeToLive
    target = DomicileTarget()