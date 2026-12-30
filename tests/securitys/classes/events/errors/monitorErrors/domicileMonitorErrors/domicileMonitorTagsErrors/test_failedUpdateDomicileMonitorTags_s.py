"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedUpdateDomicileMonitorTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileMonitorTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileMonitorTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileMonitorTags
    target = DomicileMonitorTarget()