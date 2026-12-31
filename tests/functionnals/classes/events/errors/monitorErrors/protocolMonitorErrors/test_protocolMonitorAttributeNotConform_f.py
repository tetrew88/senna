"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorAttributeNotConform
    target = ProtocolMonitorTarget()
