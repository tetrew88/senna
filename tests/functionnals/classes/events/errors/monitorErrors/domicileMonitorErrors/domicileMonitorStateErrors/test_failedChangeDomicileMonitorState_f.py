"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.domicileMonitorErrors.domicileMonitorStateErrors.failedChangeDomicileMonitorState import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeDomicileMonitorState_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeDomicileMonitorState

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeDomicileMonitorState
    target = DomicileMonitorTarget()