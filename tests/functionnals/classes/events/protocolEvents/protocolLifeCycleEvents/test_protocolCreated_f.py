"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolCreated
    target = ProtocolTarget()