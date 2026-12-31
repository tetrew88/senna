"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolTagRemoved
    target = ProtocolTarget()