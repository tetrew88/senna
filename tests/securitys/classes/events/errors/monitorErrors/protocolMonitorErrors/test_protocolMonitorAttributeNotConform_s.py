"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_protocolMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProtocolMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProtocolMonitorAttributeNotConform
    target = ProtocolMonitorTarget()
