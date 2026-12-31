"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolTagAdded
    target = ProtocolTarget()