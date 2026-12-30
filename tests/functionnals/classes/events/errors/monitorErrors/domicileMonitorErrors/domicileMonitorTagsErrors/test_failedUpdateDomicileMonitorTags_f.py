"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorTagsErrors.failedUpdateDomicileMonitorTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileMonitorTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileMonitorTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileMonitorTags
    target = DomicileMonitorTarget()