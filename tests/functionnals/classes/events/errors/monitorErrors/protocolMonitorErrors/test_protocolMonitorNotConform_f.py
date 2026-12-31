"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorNotConform
    target = ProtocolMonitorTarget()
