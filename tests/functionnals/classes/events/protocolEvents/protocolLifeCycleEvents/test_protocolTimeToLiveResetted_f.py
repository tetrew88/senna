"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolTimeToLiveResetted_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolTimeToLiveResetted

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolTimeToLiveResetted
    target = ProtocolTarget()