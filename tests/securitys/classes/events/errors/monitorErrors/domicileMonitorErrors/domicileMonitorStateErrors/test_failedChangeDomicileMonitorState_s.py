"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedChangeDomicileMonitorState import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeDomicileMonitorState_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeDomicileMonitorState

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeDomicileMonitorState
    target = DomicileMonitorTarget()