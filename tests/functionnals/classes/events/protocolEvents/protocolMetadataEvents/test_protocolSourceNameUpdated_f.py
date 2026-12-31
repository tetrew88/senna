"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_protocolSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProtocolSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProtocolSourceNameUpdated
    target = ProtocolTarget()