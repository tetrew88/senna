"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientSourceNameUpdated
    target = ServerClientTarget()
