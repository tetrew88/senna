"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolUpdated
    target = ProtocolTarget()