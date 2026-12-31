"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolTagsEvents.protocolTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolTagsUpdated
    target = ProtocolTarget()