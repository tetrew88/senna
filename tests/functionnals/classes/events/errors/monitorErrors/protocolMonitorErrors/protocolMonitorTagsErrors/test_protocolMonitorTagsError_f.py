"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.protocolMonitorErrors.protocolMonitorTagsErrors.protocolMonitorTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolMonitorTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolMonitorTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolMonitorTagsError
    target = ProtocolMonitorTarget()
