"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorNotConform
    target = ProtocolMonitorTarget()
