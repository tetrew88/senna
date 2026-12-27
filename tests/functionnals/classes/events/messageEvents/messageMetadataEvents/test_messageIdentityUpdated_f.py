"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageIdentityUpdated
    target = MessageTarget()
