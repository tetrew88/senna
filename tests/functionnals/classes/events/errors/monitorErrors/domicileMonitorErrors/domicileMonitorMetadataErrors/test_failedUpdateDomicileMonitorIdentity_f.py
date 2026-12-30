"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorMetadataErrors.failedUpdateDomicileMonitorIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileMonitorIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileMonitorIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileMonitorIdentity
    target = DomicileMonitorTarget()