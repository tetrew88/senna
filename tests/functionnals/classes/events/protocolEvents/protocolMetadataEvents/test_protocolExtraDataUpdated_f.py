"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolExtraDataUpdated
    target = ProtocolTarget()