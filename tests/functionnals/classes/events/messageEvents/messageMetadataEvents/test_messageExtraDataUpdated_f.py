"""extra import"""
import unittest

"""core imports"""
from classes.events.messageEvents.messageMetadataEvents.messageExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_messageExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the MessageExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = MessageExtraDataUpdated
    target = MessageTarget()
